#!/usr/bin/env bash
# Control host. Step 1 runs the sample's own teardown ON the EC2; then deletes the results bucket + dashboard, terminates the EC2 and removes every gvtest-gl-* resource.
export AWS_PROFILE=${AWS_PROFILE:-glb_ruiliang_2nd_ada} AWS_DEFAULT_REGION=us-east-1 AWS_PAGER=""
D="$(cd "$(dirname "$0")" && pwd)"; source "${STATE:-/tmp/gvtest-gl-state.env}"
C="--cli-connect-timeout 10 --cli-read-timeout 60"
echo "[1] sample teardown on the EC2"
"$D/lib_ssm.sh" - 600 <<'S'
sudo -u ec2-user -H bash -lc 'export PATH=$HOME/.local/bin:$PATH GREENLIGHT_DEMO_PROFILE=gvtest AWS_PROFILE=gvtest; cd ~/aws-greenlight-help-desk-sample/agentcore && ./demo.sh teardown --yes 2>&1 | tail -40'
S
echo "[2] results bucket (version-aware) + dashboards"
B=greenlight-results-$ACCOUNT-us-east-1
if aws s3api head-bucket --bucket $B $C 2>/dev/null; then
  python3 - "$B" <<'P'
import boto3,sys
b=boto3.Session().resource("s3").Bucket(sys.argv[1]); b.object_versions.delete(); print("emptied")
P
  aws s3api delete-bucket --bucket $B $C && echo "bucket deleted"
fi
for d in $(aws cloudwatch list-dashboards --dashboard-name-prefix PolicyBuilder- --query 'DashboardEntries[].DashboardName' --output text $C); do aws cloudwatch delete-dashboards --dashboard-names $d $C && echo "dashboard $d deleted"; done
echo "[3] EC2 + IAM + SG"
aws ec2 terminate-instances --instance-ids $IID $C >/dev/null; aws ec2 wait instance-terminated --instance-ids $IID $C && echo terminated
aws ec2 delete-security-group --group-id $SG $C && echo "sg deleted"
aws iam remove-role-from-instance-profile --instance-profile-name gvtest-gl-ec2-profile --role-name gvtest-gl-ec2-role $C
aws iam delete-instance-profile --instance-profile-name gvtest-gl-ec2-profile $C
for a in $(aws iam list-attached-role-policies --role-name gvtest-gl-ec2-role --query 'AttachedPolicies[].PolicyArn' --output text $C); do aws iam detach-role-policy --role-name gvtest-gl-ec2-role --policy-arn $a $C; done
aws iam delete-role-policy --role-name gvtest-gl-ec2-role --policy-name gvtest-gl-demo-base $C
aws iam delete-role --role-name gvtest-gl-ec2-role $C
for k in read enforce; do aws iam delete-policy --policy-arn arn:aws:iam::$ACCOUNT:policy/gvtest-gl-greenlight-$k $C 2>/dev/null; done
echo done
