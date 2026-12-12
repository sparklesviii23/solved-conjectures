#!/bin/sh
set -eu
t=$1
export NU=$2 DIR=$3
python pack.py "$t.npz" "$t-k.gz" 4 0 .764 .4 12 10 6 >"$t-pack.log"
python3 -IS export.py "$t-k.gz" "$t-v.gz" >>"$t-pack.log"
python3 -IS replay.py "$t-v.gz" 191/250 "$NU" "$DIR" >"$t-exact.log"
