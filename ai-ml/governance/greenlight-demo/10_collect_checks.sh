#!/usr/bin/env bash
# Runs ON the EC2 (root): secret scan of .greenlight, sizes, what the service saw.
cd ~ec2-user/aws-greenlight-help-desk-sample/agentcore
echo "--- du"; du -sh .greenlight traffic logs 2>/dev/null
echo "--- secret-pattern scan in .greenlight (AKIA/ASIA, aws_secret, token, Bearer, password=, private key):"
grep -rIlE "AKIA[0-9A-Z]{16}|ASIA[0-9A-Z]{16}|aws_secret_access_key|SessionToken|Bearer [A-Za-z0-9._-]{20,}|BEGIN (RSA |EC )?PRIVATE KEY|x-amz-security-token" .greenlight | head; echo "(end secret scan)"
echo "--- 12-digit account id occurrences (files):"; grep -rIlE "[0-9]{12}" .greenlight | wc -l
echo "--- service-calls (what went to Greenlight service):"
for f in .greenlight/runs/*/service-calls.jsonl; do echo $f; wc -l < $f; python3 - "$f" <<'P'
import json,sys,collections
c=collections.Counter(); 
for l in open(sys.argv[1]):
    try: d=json.loads(l)
    except: continue
    c[d.get("operation") or d.get("op") or d.get("call") or str(list(d.keys())[:3])]+=1
print(dict(c))
P
done
echo "--- config/onboarding files"; cat .greenlight/config.json | sed 's/[0-9]\{12\}/ACCOUNT/g'; echo; ls .greenlight .greenlight/verified/*
echo "--- other .greenlight dirs in HOME?"; ls -a ~ec2-user | head -40; ls ~ec2-user/.claude ~ec2-user/.claude/plugins 2>/dev/null | head -20
echo "--- on-disk footprint"; du -sh ~ec2-user/aws-greenlight-for-agents ~ec2-user/policy-builder-deps ~ec2-user/.local/share/aws-cli ~ec2-user/.cache/uv ~ec2-user/.local/bin 2>/dev/null
