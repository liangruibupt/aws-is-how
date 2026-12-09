#!/usr/bin/env bash
# Control host (Mac): create the throwaway EC2 + role + SG for the Greenlight demo.
# Everything is named gvtest-gl-* and tagged Project=governance-demo-gl. No inbound rules, no key pair, SSM only.
set -euo pipefail
export AWS_PROFILE=${AWS_PROFILE:-glb_ruiliang_2nd_ada} AWS_DEFAULT_REGION=us-east-1 AWS_PAGER=""
HERE="$(cd "$(dirname "$0")" && pwd)"
STATE=${STATE:-/tmp/gvtest-gl-state.env}   # kept OUTSIDE the repo (holds the account id)
ACCOUNT=$(aws sts get-caller-identity --query Account --output text --cli-connect-timeout 10 --cli-read-timeout 30)
ITYPE=${ITYPE:-c7i.xlarge}
TAGS='Key=Project,Value=governance-demo-gl'
t0=$(date +%s)
cat > /tmp/gvtest-trust.json <<'J'
{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":{"Service":"ec2.amazonaws.com"},"Action":"sts:AssumeRole"}]}
J
aws iam create-role --role-name gvtest-gl-ec2-role --assume-role-policy-document file:///tmp/gvtest-trust.json --tags $TAGS --cli-connect-timeout 10 --cli-read-timeout 30 >/dev/null
aws iam attach-role-policy --role-name gvtest-gl-ec2-role --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore --cli-connect-timeout 10 --cli-read-timeout 30
ACCOUNT=$ACCOUNT envsubst < "$HERE/policies/ec2-role-policy.template.json" > /tmp/gvtest-role-policy.json
aws iam put-role-policy --role-name gvtest-gl-ec2-role --policy-name gvtest-gl-demo-base --policy-document file:///tmp/gvtest-role-policy.json --cli-connect-timeout 10 --cli-read-timeout 30
aws iam create-instance-profile --instance-profile-name gvtest-gl-ec2-profile --tags $TAGS --cli-connect-timeout 10 --cli-read-timeout 30 >/dev/null
aws iam add-role-to-instance-profile --instance-profile-name gvtest-gl-ec2-profile --role-name gvtest-gl-ec2-role --cli-connect-timeout 10 --cli-read-timeout 30
VPC=$(aws ec2 describe-vpcs --filters Name=is-default,Values=true --query 'Vpcs[0].VpcId' --output text --cli-connect-timeout 10 --cli-read-timeout 30)
SG=$(aws ec2 create-security-group --group-name gvtest-gl-sg --description "gvtest greenlight demo, no inbound" --vpc-id "$VPC" --tag-specifications "ResourceType=security-group,Tags=[{Key=Project,Value=governance-demo-gl},{Key=Name,Value=gvtest-gl-sg}]" --query GroupId --output text --cli-connect-timeout 10 --cli-read-timeout 30)
AMI=$(aws ssm get-parameter --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 --query Parameter.Value --output text --cli-connect-timeout 10 --cli-read-timeout 30)
echo "vpc=$VPC sg=$SG ami=$AMI type=$ITYPE"
IID=""
for try in 1 2 3 4 5 6; do
  if IID=$(aws ec2 run-instances --image-id "$AMI" --instance-type "$ITYPE" --security-group-ids "$SG" \
      --iam-instance-profile Name=gvtest-gl-ec2-profile --metadata-options HttpTokens=required,HttpEndpoint=enabled \
      --block-device-mappings 'DeviceName=/dev/xvda,Ebs={VolumeSize=40,VolumeType=gp3,Encrypted=true,DeleteOnTermination=true}' \
      --tag-specifications "ResourceType=instance,Tags=[{Key=Name,Value=gvtest-gl-demo},{Key=Project,Value=governance-demo-gl}]" "ResourceType=volume,Tags=[{Key=Project,Value=governance-demo-gl}]" \
      --query 'Instances[0].InstanceId' --output text --cli-connect-timeout 10 --cli-read-timeout 60 2>/tmp/gvtest-run.err); then break; fi
  cat /tmp/gvtest-run.err; IID=""; sleep 10
done
[ -n "$IID" ] || { echo "run-instances failed"; exit 1; }
printf 'ACCOUNT=%s\nIID=%s\nSG=%s\nITYPE=%s\n' "$ACCOUNT" "$IID" "$SG" "$ITYPE" > "$STATE"
aws ec2 wait instance-running --instance-ids "$IID" --cli-connect-timeout 10 --cli-read-timeout 60
echo "running after $(( $(date +%s)-t0 ))s; waiting for SSM Online"
for i in $(seq 1 40); do
  st=$(aws ssm describe-instance-information --filters Key=InstanceIds,Values="$IID" --query 'InstanceInformationList[0].PingStatus' --output text --cli-connect-timeout 10 --cli-read-timeout 30 2>/dev/null || true)
  [ "$st" = Online ] && break; sleep 8
done
echo "instance=$IID ssm=$st total=$(( $(date +%s)-t0 ))s"
