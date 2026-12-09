#!/usr/bin/env bash
# Runs ON the EC2 as root. usage: 06_drive.sh <label> [drive_traffic args...]   -> runs drive_traffic.py, output in ~ec2-user/drive-<label>.log
L=$1; shift
sudo -u ec2-user -H bash -lc "
export GREENLIGHT_DEMO_PROFILE=gvtest AWS_PROFILE=gvtest AWS_DEFAULT_REGION=us-east-1 PATH=\$HOME/.local/bin:\$PATH
cd ~/aws-greenlight-help-desk-sample/agentcore
S=\$(date +%s); ../.venv/bin/python scripts/drive_traffic.py $* > ~/drive-$L.log 2>&1; echo rc=\$? secs=\$((\$(date +%s)-S)) >> ~/drive-$L.log
tail -n 40 ~/drive-$L.log
"
