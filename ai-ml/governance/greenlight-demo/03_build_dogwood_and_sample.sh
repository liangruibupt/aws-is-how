#!/usr/bin/env bash
# Runs ON the EC2 as root. Builds Dogwood CLI 1.1.0 from source (documented command) and unzips the help desk sample.
sudo -u ec2-user -H bash -lc '
export PATH=$HOME/.npm-global/bin:$HOME/.local/bin:$HOME/.cargo/bin:$PATH
cd ~
S=$(date +%s)
nohup bash -c "cargo +1.97.1 install --locked --root ~/policy-builder-deps dogwood-cli@1.1.0 > ~/dogwood-build.log 2>&1; echo \$((\$(date +%s)-'$S'))s > ~/dogwood-build.secs" >/dev/null 2>&1 &
curl -fsSLO https://downloads.aws.com/aws-greenlight/plugins/LTS/latest/aws-greenlight-toolkit.zip
unzip -qo aws-greenlight-toolkit.zip "aws-greenlight-help-desk-sample/*"
ls ~ ~/aws-greenlight-help-desk-sample
'
