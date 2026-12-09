#!/usr/bin/env bash
# usage: lib_pull.sh <remote-dir-or-file(s) relative to ~ec2-user> <local-tar.gz>   Pulls files from the EC2 via SSM in 16KB base64 chunks.
# Account id is redacted by lib_ssm.sh in transit only for stdout text; tar content is base64, so redact LOCALLY after extracting.
set -eu
D="$(cd "$(dirname "$0")" && pwd)"; SRC="$1"; OUT="$2"
export ACCOUNT_KEEP=1
"$D/lib_ssm.sh" - 60 > /dev/null <<S
cd ~ec2-user && tar czf /tmp/pull.tgz --exclude=request.json --exclude=cache --exclude=first-pass --exclude=without-candidates $SRC 2>/dev/null; base64 -w0 /tmp/pull.tgz > /tmp/pull.b64; wc -c < /tmp/pull.b64 > /tmp/pull.size
S
SIZE=$("$D/lib_ssm.sh" - 30 <<< 'cat /tmp/pull.size' | head -1 | tr -d ' ')
: > "$OUT.b64"; off=0
while [ "$off" -lt "$SIZE" ]; do
  "$D/lib_ssm.sh" - 30 <<< "tail -c +$((off+1)) /tmp/pull.b64 | head -c 16000" | sed '/^\[ssm status/d' | tr -d '\n' >> "$OUT.b64"
  off=$((off+16000))
done
python3 -c "import base64,sys;open(sys.argv[2],\"wb\").write(base64.b64decode(open(sys.argv[1]).read()))" "$OUT.b64" "$OUT" && rm "$OUT.b64"; ls -la "$OUT"
