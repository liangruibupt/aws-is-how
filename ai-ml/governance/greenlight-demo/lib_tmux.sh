#!/usr/bin/env bash
# usage: lib_tmux.sh text "<text to type + Enter>" | key <Enter|Down|Up|1|...> | cap [N lines] | wait <seconds> then cap
# Drives the Claude Code TUI in tmux session "gl" on the demo EC2.
D="$(cd "$(dirname "$0")" && pwd)"; cmd=$1; shift
case $cmd in
  text) printf '%s' "$1" | base64 -w0 2>/dev/null > /tmp/_t.b64 || printf '%s' "$1" | base64 | tr -d '\n' > /tmp/_t.b64
        "$D/lib_ssm.sh" - 30 >/dev/null <<S
sudo -u ec2-user tmux send-keys -t gl -l "\$(echo $(cat /tmp/_t.b64) | base64 -d)"; sleep 1; sudo -u ec2-user tmux send-keys -t gl Enter
S
        ;;
  key)  "$D/lib_ssm.sh" - 30 >/dev/null <<S
sudo -u ec2-user tmux send-keys -t gl $*
S
        ;;
  cap)  "$D/lib_ssm.sh" - 30 <<S | grep -v '^\[ssm status' 
sudo -u ec2-user tmux capture-pane -t gl -p -S -${1:-60} | grep -v '^\s*\$' | tail -n ${1:-60}
S
        ;;
esac
