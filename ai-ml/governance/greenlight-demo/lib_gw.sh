#!/usr/bin/env bash
# Control host: snapshot the sample gateway's engine mode + policy list (name, status, mode) with the admin profile. usage: lib_gw.sh <label>
export AWS_PROFILE=${AWS_PROFILE:-glb_ruiliang_2nd_ada} AWS_DEFAULT_REGION=us-east-1 AWS_PAGER=""
source /tmp/gvtest-gl-state.env
GWID=$(aws bedrock-agentcore-control list-gateways --query "items[?starts_with(name,'greenlightdemo-helpdesk')].gatewayId|[0]" --output text --cli-connect-timeout 10 --cli-read-timeout 30)
GW=$(aws bedrock-agentcore-control get-gateway --gateway-identifier "$GWID" --cli-connect-timeout 10 --cli-read-timeout 30)
EID=$(aws bedrock-agentcore-control list-policy-engines --query "policyEngines[?starts_with(name,'greenlightdemo')].policyEngineId|[0]" --output text --cli-connect-timeout 10 --cli-read-timeout 30)
{
echo "## $1  $(date -u +%H:%M:%SZ)"
echo "engine mode on gateway: $(echo "$GW" | python3 -c 'import json,sys;d=json.load(sys.stdin);print(json.dumps(d.get("policyEngineConfiguration",{}).get("mode")))')"
aws bedrock-agentcore-control list-policies --policy-engine-id "$EID" --cli-connect-timeout 10 --cli-read-timeout 30 --output json | python3 -c '
import json,sys
for p in sorted(json.load(sys.stdin)["policies"],key=lambda x:x["name"]): print("  %-52s %-8s %s"%(p["name"],p.get("status"),p.get("validationMode") or p.get("enforcementMode") or ""))'
} | sed "s/$ACCOUNT/ACCOUNT/g" | tee -a "$(dirname "$0")/results/gateway_snapshots.txt"
