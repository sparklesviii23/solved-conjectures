#!/bin/zsh
# Run a command, kill it if its resident memory exceeds 3500 MB or it runs over 1500 s.
"$@" &
pid=$!
t=0
while kill -0 $pid 2>/dev/null; do
  rss=$(ps -o rss= -p $pid 2>/dev/null | tr -d ' ')
  if [[ -n "$rss" && $rss -gt 3584000 ]]; then echo "WATCHDOG: killed at ${rss} KB" >&2; pkill -P $pid; kill $pid; fi
  if [[ $t -gt 1500 ]]; then echo "WATCHDOG: killed after ${t} s" >&2; pkill -P $pid; kill $pid; fi
  sleep 2; t=$((t+2))
done
wait $pid
