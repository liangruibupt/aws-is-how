#!/usr/bin/env bash
# usage: lib_ssm.sh <script-file|-> [timeout-seconds]   Runs the script on the demo EC2 as root via SSM, prints stdout/stderr.
# Use "sudo -u ec2-user -H bash -lc '...'" inside the script to run as ec2-user.
set -euo pipefail
export AWS_PROFILE=${AWS_PROFILE:-glb_ruiliang_2nd_ada} AWS_DEFAULT_REGION=us-east-1 AWS_PAGER=""
source "${STATE:-/tmp/gvtest-gl-state.env}"
SRC=${1:--}; TMO=${2:-120}
BODY=$( [ "$SRC" = - ] && cat || cat "$SRC")
B64=$(printf '%s' "$BODY" | base64 | tr -d '\n')
CMD="echo $B64 | base64 -d > /tmp/ssm_job.sh; bash /tmp/ssm_job.sh 2>&1"
CID=$(aws ssm send-command --instance-ids "$IID" --document-name AWS-RunShellScript --timeout-seconds "$TMO" \
  --parameters "{\"commands\":[\"$CMD\"],\"executionTimeout\":[\"$TMO\"]}" --query Command.CommandId --output text \
  --cli-connect-timeout 10 --cli-read-timeout 30)
for i in $(seq 1 $((TMO/2+10))); do
  sleep 2
  S=$(aws ssm get-command-invocation --command-id "$CID" --instance-id "$IID" --query Status --output text --cli-connect-timeout 10 --cli-read-timeout 30 2>/dev/null || echo Pending)
  case "$S" in Success|Failed|TimedOut|Cancelled) break;; esac
done
aws ssm get-command-invocation --command-id "$CID" --instance-id "$IID" --query 'StandardOutputContent' --output text --cli-connect-timeout 10 --cli-read-timeout 30 | sed "s/$ACCOUNT/ACCOUNT/g"
echo "[ssm status: $S]"
