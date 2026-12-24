#!/bin/sh
# sequential beam searches for a counterexample to U / strict Theorem 1 (one job at a time)
cd "$(dirname "$0")"
for spec in "2 ../r2/T4.txt 1" "2 G4.txt 2" "2 G5.txt 3" "2 ../search/G8.txt 4" "3 T5.txt 5"; do
  set -- $spec
  echo "== I=$1 base=$2 seed=$3"; perl -e "alarm shift; exec @ARGV" 600 ./uext $1 150 24 $3 40000 < $2
done
