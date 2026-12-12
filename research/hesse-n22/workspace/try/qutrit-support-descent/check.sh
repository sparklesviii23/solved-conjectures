#!/bin/sh
set -eu
d=$(pwd)
n="$1"
v="$2"
cd "$(mktemp -d)"
python3 -IS -u "$d/replay.py" "$d/v$n.gz" "$v" "$n" >"$d/exact$n.log"
python3 -IS -u "$d/audit.py" "$d/v$n.gz" "$v" "$n" >"$d/audit$n.log"
for task in contraction angles masses; do
    python3 -IS -u "$d/$task.py" "$d/v$n.gz" >"$d/$task$n.log"
done
if python3 -IS "$d/replay.py" "$d/v$n.gz" "$v" 9 >bad.log 2>&1; then exit 1;fi
grep 'assert certificate\[' bad.log
for task in exact audit contraction angles masses; do
    tail -1 "$d/$task$n.log"|grep PASS
done
