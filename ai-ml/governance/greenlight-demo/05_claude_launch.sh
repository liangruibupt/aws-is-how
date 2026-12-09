#!/usr/bin/env bash
# Runs ON the EC2 as root. Starts Claude Code (Bedrock, instance role) in tmux session "gl" inside the sample's agentcore folder.
sudo -u ec2-user -H bash -lc '
export PATH=$HOME/.npm-global/bin:$HOME/.local/bin:$HOME/.cargo/bin:$HOME/policy-builder-deps/bin:$PATH
cd ~/aws-greenlight-help-desk-sample/agentcore
mkdir -p .claude
cat > .claude/settings.local.json <<J
{
  "env": {
    "CLAUDE_CODE_USE_BEDROCK": "1",
    "AWS_REGION": "us-east-1",
    "ANTHROPIC_MODEL": "us.anthropic.claude-sonnet-5-5",
    "ANTHROPIC_SMALL_FAST_MODEL": "us.anthropic.claude-haiku-4-5-20251001-v1:0",
    "GREENLIGHT_DEMO_PROFILE": "gvtest",
    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"
  },
  "permissions": {
    "allow": [
      "Bash(sh *scripts/run *)", "Bash(sh scripts/run *)", "Bash(ls *)", "Bash(cat *)", "Bash(pwd)", "Bash(sed *)",
      "Bash(aws sts get-caller-identity*)", "Bash(aws configure list-profiles*)", "Bash(uv *)", "Bash(dogwood *)",
      "Bash(../.venv/bin/python scripts/*)", "Bash(python3 *)", "Bash(grep *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)",
      "Bash(mkdir *)", "Bash(open *)", "Bash(xdg-open *)", "Read", "Edit", "Write", "WebFetch"
    ]
  }
}
J
tmux kill-session -t gl 2>/dev/null
tmux new-session -d -s gl -x 200 -y 50 "cd ~/aws-greenlight-help-desk-sample/agentcore && CLAUDE_CODE_USE_BEDROCK=1 AWS_REGION=us-east-1 claude --model us.anthropic.claude-sonnet-5-5; sleep 3600"
sleep 12; tmux capture-pane -t gl -p | tail -30
'
