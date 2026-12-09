#!/usr/bin/env bash
# Runs ON the EC2 as root. Starts the help desk sample setup in the background (log: ~ec2-user/setup.log).
sudo -u ec2-user -H bash -lc '
export PATH=$HOME/.npm-global/bin:$HOME/.local/bin:$HOME/.cargo/bin:$PATH
export GREENLIGHT_DEMO_PROFILE=gvtest AWS_PROFILE=gvtest AWS_DEFAULT_REGION=us-east-1
cd ~/aws-greenlight-help-desk-sample/agentcore
S=$(date +%s)
nohup bash -c "./demo.sh setup > ~/setup.log 2>&1; echo \$((\$(date +%s)-'$S')) > ~/setup.secs" >/dev/null 2>&1 &
sleep 45; tail -n 30 ~/setup.log
'
