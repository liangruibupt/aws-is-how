#!/usr/bin/env bash
# Runs ON the EC2 (root). Presses "1" on Claude Code's plain shell-command permission prompts (the human "yes" for read-only commands),
# and STOPS (without pressing anything) on: a Greenlight question (AskUserQuestion), any prompt whose command mentions approval/deploy/apply/
# rollback/promote/remove/delete/teardown/put-/update-, the Greenlight hook's confirmation, or ~LIMIT seconds. Prints the final screen.
LIMIT=${LIMIT:-270}; T0=$(date +%s); last=""; same=0
cap(){ sudo -u ec2-user tmux capture-pane -t gl -p -S -45; }
while [ $(( $(date +%s)-T0 )) -lt $LIMIT ]; do
  s=$(cap)
  if echo "$s" | grep -q "Enter to select"; then echo "[auto] STOP: question"; break; fi
  if echo "$s" | grep -q "Do you want to proceed?"; then
    cmdbox=$(echo "$s" | sed -n '/Run shell command/,/Do you want to proceed/p')
    if echo "$cmdbox" | grep -qiE "approves a policy set|approval[[:space:]]+approve|rollback|promote|remove|delete|teardown|put-|update-|create-|drop|rm |--undo|apply"; then echo "[auto] STOP: guarded command"; break; fi
    sudo -u ec2-user tmux send-keys -t gl 1; sleep 3; continue
  fi
  if echo "$s" | grep -qE "Do you want to|Allow |Yes, and"; then echo "[auto] STOP: other prompt"; break; fi
  if [ "$s" = "$last" ]; then same=$((same+1)); else same=0; last="$s"; fi
  [ $same -ge 8 ] && { echo "[auto] STOP: idle"; break; }
  sleep 5
done
echo "[auto] elapsed $(( $(date +%s)-T0 ))s"
sudo -u ec2-user tmux capture-pane -t gl -p -S -50 | grep -v '^\s*$' | tail -n ${TAIL:-40}
