#!/bin/bash
# replay.sh: rebuild and re-check every claim of result.md (about 5 minutes; peak about 3.7 GB, one job at a time).
# Writes replay.log. Needs cc and the Python at $P.
set -u
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
P=python3
LOG="$D/replay.log"; : > "$LOG"
say(){ echo "$@" | tee -a "$LOG"; }
say "== build"
(cd sat && for f in gen gen2 gen3; do cc -O2 -o $f $f.c || exit 1; done)
(cd construct && for f in check l1check q4 gq; do cc -O2 -o $f $f.c || exit 1; done)
say "== 1. Hilbert depth = k(n,d) (exact integers)"
$P -I hd/hdtest.py 6 200 | tail -1 | tee -a "$LOG"
$P -I hd/hdtest.py 30 400 | tail -1 | tee -a "$LOG"
say "== 2. Theorem L checked by computer for all tight (d,q) with n <= 22"
(cd construct && ./l1check 22) > construct/l1check.replay.log
say "OK lines: $(grep -c ' OK$' construct/l1check.replay.log) of $(wc -l < construct/l1check.replay.log)"
say "== 3. stored SAT partitions (truncated form) re-checked by sat/check.py"
for f in sat/parts/*.txt; do b=$(basename $f .txt); b=${b#L1_}; d=${b#d}; d=${d%%n*}; n=${b##*n}; k=$(( (n-d)/(d+1) + d ));
  echo "$f: $($P -I sat/check.py $n $d $k $f)" | tee -a "$LOG"; done
say "== 4. tight cases: layer 1 + local search + matching (gq), streamed into the independent checker (construct/check)"
for dq in "1 4" "1 5" "1 6" "1 7" "1 8" "2 4" "2 5" "2 6" "2 7" "2 8" "2 9" "3 4" "3 5" "3 6" "3 7" "4 4" "4 5" "4 6" "5 4" "6 4"; do
  set -- $dq; d=$1; q=$2; n=$(( d + q*(d+1) )); k=$(( d+q ))
  r=$(cd construct && ./gq $d $q 1 100000000 - 2>/dev/null | ./check $n $d $k); say "gq d=$d q=$q | $r"; done
say "== 5. closure under Lemma R (own results only = mode A; with d = 1 from the literature = mode B)"
grep -h "VALID" "$LOG" | grep -v INVALID > construct/replay_valid.log
$P -I sat/closure.py sat/run.log,construct/replay_valid.log 8 60 | tee -a "$LOG"
say "== done: $(grep -c INVALID "$LOG") INVALID lines"
