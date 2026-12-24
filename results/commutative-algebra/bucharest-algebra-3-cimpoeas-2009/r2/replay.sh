#!/bin/bash
# replay.sh (round 2): rebuild and re-check every computational claim of result_r2.md.
# One heavy job at a time; peak about 1 GB; about 6 minutes. Writes logs/replay.log.
set -u
D="$(cd "$(dirname "$0")" && pwd)"; cd "$D"
P=python3
LOG="$D/logs/replay.log"; : > "$LOG"
say(){ echo "$@" | tee -a "$LOG"; }
say "== build"
for f in nest gen chk hyb; do cc -O2 -o $f $f.c || exit 1; done
say "== 1. Bracket Lemma: chain property (Nest), exhaustive, base and recursive families"
t0=$(date +%s)
for a in 1 2 3 4 5 6; do for K in 2 3 4 5 6 7 8 9 10; do n=$(( (a+1)*(K-1)+1 )); for l in $a $((a+1)); do
  if [ $n -le 26 ] && [ $((K-l)) -ge 0 ]; then ./nest $n $K $a $l >> "$LOG"; fi; done; done; done
for p in "14 5 2" "16 5 2" "18 6 2" "20 6 2" "22 7 2" "25 8 2" "14 4 3" "17 4 3" "20 5 3" "24 6 3" "22 5 3" "26 6 3" "17 4 4" "21 4 4" "24 5 4" "26 5 4"; do   # "25 4 5" removed: it has l > K, outside the test's range
  set -- $p; ./nest $1 $2 0 $3 r >> "$LOG"; done
say "nest: $(grep -c ' OK$' "$LOG") OK lines; FAIL lines (all must have l = a+1): $(grep -c FAIL "$LOG"); $(( $(date +%s)-t0 )) s"
say "== 2. Theorem M constructions (Theorem L + Bracket Lemma + Lemma P), streamed into the independent checker"
for dq in "3 4" "4 4" "5 4" "6 4" "7 4" "6 5"; do set -- $dq; d=$1; q=$2; n=$(( d + q*(d+1) )); k=$(( d+q ))
  t0=$(date +%s); r=$(./gen $d $q 2>/dev/null | ./chk $n $d $k); say "gen d=$d q=$q | $r | $(( $(date +%s)-t0 )) s"; done
say "== 3. (d,q) = (5,5): peeled parts by the bracket family, residual by local search (seed 1)"
t0=$(date +%s); r=$(./hyb 5 5 2 1 2000000000 2>/dev/null | ./chk 35 5 10); say "hyb d=5 q=5 P=2 | $r | $(( $(date +%s)-t0 )) s"
say "== 4. closure under Lemma R (own results only)"
$P -I closure2.py ../sat/run.log,../construct/replay_valid.log,"$LOG" 12 120 | tee -a "$LOG"
say "== done: $(grep -c INVALID "$LOG") INVALID lines"
