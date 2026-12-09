#!/usr/bin/env bash
# Runs ON the EC2 as root; drives everything as ec2-user. Installs Greenlight (official installer), Dogwood CLI from source, and the sample.
T0=$(date +%s); lap(){ echo "[t+$(( $(date +%s)-T0 ))s] $*"; }
sudo -u ec2-user -H bash -lc '
export PATH=$HOME/.npm-global/bin:$HOME/.local/bin:$HOME/.cargo/bin:$PATH
cd ~
curl -fsSLo install.sh https://downloads.aws.com/aws-greenlight/plugins/LTS/latest/install.sh
sha256sum install.sh
# the aws profile used by Greenlight and the sample: instance role, no static keys
mkdir -p ~/.aws; printf "[profile gvtest]\nregion = us-east-1\ncredential_source = Ec2InstanceMetadata\n" > ~/.aws/config
export AWS_PROFILE=gvtest
# snapshot of $HOME before
find ~ -maxdepth 4 -not -path "*/.cargo/*" -not -path "*/.rustup/*" -not -path "*/.npm-global/*" -not -path "*/.npm/*" > /tmp/home.before
bash install.sh --yes --agents claude
echo "installer rc=$?"
'
lap "installer done"
