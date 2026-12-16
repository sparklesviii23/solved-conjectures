#!/bin/zsh
# Replay: ./run.sh G NP   (genus bound, number of processes); outputs out_G_r.txt
G=$1; NP=$2
for r in $(seq 0 $((NP-1))); do ./ns $G $NP $r 25 4 > out_${G}_$r.txt & done
wait
