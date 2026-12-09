#!/usr/bin/env bash
# Runs ON the EC2 as root: prints Greenlight's own read + enforce IAM policies for the sample gateway into ~ec2-user/gl-perms.json
sudo -u ec2-user -H bash -lc '
export PATH=$HOME/.local/bin:$HOME/policy-builder-deps/bin:$PATH
cd ~/.claude/plugins/cache/aws-greenlight/greenlight-for-agents/0.2.1/skills/agent-policies
D=~/aws-greenlight-help-desk-sample/agentcore/demo-state.json
J() { python3 -c "import json;print(json.load(open(\"$D\"))[\"$1\"])"; }
ACC=$(J account_id)
sh scripts/run aws.permissions policy --target-type agentcore --account $ACC --region us-east-1 --gateway-id $(J gateway_id) \
  --gateway-role $(J gateway_role_arn) --policy-engine-id $(J policy_engine_id) --log-group $(J application_log_group) \
  --results-bucket greenlight-results-$ACC-us-east-1 > ~/gl-perms.json 2>~/gl-perms.err
python3 - <<P
import json; d=json.load(open("/home/ec2-user/gl-perms.json"))
print(list(d.keys()))
for k,v in d.items():
    if isinstance(v,dict) and "Statement" in v or (isinstance(v,dict) and "policy" in v): print(k, "statements:", len(v.get("Statement", v.get("policy",{}).get("Statement",[]))), "bytes:", len(json.dumps(v)))
    else: print(k, str(v)[:300])
P
'
