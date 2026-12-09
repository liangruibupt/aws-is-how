#!/usr/bin/env bash
# Runs ON the EC2 as root (via SSM). Installs prerequisites for Greenlight + Claude Code, as ec2-user where possible.
set -uo pipefail
T0=$(date +%s); lap(){ echo "[t+$(( $(date +%s)-T0 ))s] $*"; }
dnf install -y gcc gcc-c++ make git tmux unzip tar jq nodejs22 nodejs22-npm >/tmp/dnf.log 2>&1; lap "dnf done rc=$?"
node --version; npm --version
sudo -u ec2-user -H bash -lc '
set -e
curl --proto "=https" --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal --default-toolchain 1.97.1 >/tmp/rustup.log 2>&1
. ~/.cargo/env; rustc --version; cargo --version
mkdir -p ~/.npm-global && npm config set prefix ~/.npm-global
npm install -g @anthropic-ai/claude-code >/tmp/npm-claude.log 2>&1
echo "export PATH=\$HOME/.npm-global/bin:\$HOME/.local/bin:\$HOME/.cargo/bin:\$PATH" >> ~/.bashrc
export PATH=$HOME/.npm-global/bin:$PATH; claude --version
'
lap "bootstrap done"
