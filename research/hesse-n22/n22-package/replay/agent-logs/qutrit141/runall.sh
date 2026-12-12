#!/bin/zsh
# Replay driver for the qutrit141 section agent (scratch script; logs go to the package).
set -u
PKG=/Users/vii/Projects/harness/proof-harness/n22-formalization/research/hesse-n22/n22-package
REPO=/Users/vii/Projects/harness/proof-harness/n22-formalization
TRY=$REPO/research/hesse-n22/workspace/try
A=$TRY/free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz
LOG=$PKG/replay/agent-logs/qutrit141
S=/private/tmp/claude-501/s/255504328223/scratchpad/qutrit141/final
rm -rf $S; mkdir -p $S
run() {  # name, then command words
  local name=$1; shift
  local dir=$S/$name; mkdir -p $dir
  {
    echo "# $name"
    echo "# date: $(date -u '+%Y-%m-%dT%H:%M:%SZ')"
    echo "# host python: $(python3 --version 2>&1) at $(command -v python3)"
    echo "# cwd (empty directory): $dir"
    echo "# entries in cwd before run: $(ls -A $dir | wc -l | tr -d ' ')"
    echo "# command: /usr/bin/time -l $*"
    echo "## stdout"
  } > $LOG/$name.log
  ( cd $dir && /usr/bin/time -l "$@" > $S/$name.stdout 2> $S/$name.stderr ); local rc=$?
  cat $S/$name.stdout >> $LOG/$name.log
  {
    echo "## stderr (timing lines from /usr/bin/time -l; program stderr if any)"
    grep -E "real|maximum resident set size|peak memory footprint|Error|error|Traceback|assert" $S/$name.stderr
    echo "## exit code: $rc"
  } >> $LOG/$name.log
}
run main_replay python3 -ISB $A
run main_replay_optimized python3 -O -ISB $A
run star_chart python3 -ISB $PKG/tools/qutrit141_star_chart.py $A
run examples python3 -ISB $PKG/tools/qutrit141_examples.py $A $PKG/paper/tables/qutrit141-examples.tex
run tables python3 -ISB $PKG/tools/qutrit141_tables.py $A $TRY/free-mass-cover/recovery/conditional-pair/profiles $PKG/paper/tables/qutrit141-profiles.tex
run corrupt python3 -ISB $PKG/tools/qutrit141_corrupt.py $A $S/corrupt-work
{
  echo "# provenance and byte-equality checks"
  echo "# date: $(date -u '+%Y-%m-%dT%H:%M:%SZ')"
  echo "## git blob of the archive at a8257b9 and ed298cb, and of the working copy"
  git -C $REPO rev-parse a8257b9:research/hesse-n22/workspace/try/free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz
  git -C $REPO rev-parse ed298cb:research/hesse-n22/workspace/try/free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz
  git -C $REPO hash-object $A
  echo "## sha256 of archive and checked-out sources"
  shasum -a 256 $A $TRY/free-mass-cover/recovery/conditional-pair/conditional.py $TRY/free-mass-cover/fixedframe/paircover/verify.py $TRY/joint-certificates/qutrit-moments/check.py $TRY/free-mass-cover/ladder/normalized-polar/verify_polar_extension.pyz | sed "s#$TRY/##"
  U=$S/unz; rm -rf $U; mkdir -p $U/a $U/b
  (cd $U/a && unzip -q $A); (cd $U/b && unzip -q $TRY/free-mass-cover/ladder/normalized-polar/verify_polar_extension.pyz)
  echo "## sha256 of archive members"
  (cd $U/a && find . -type f | sort | xargs shasum -a 256)
  echo "## byte equality: archive members vs loose sources (cmp; 'same' means identical)"
  for f in $TRY/free-mass-cover/recovery/conditional-pair/profiles/*.json; do b=$(basename $f); cmp -s $f $U/a/middle/$b && echo "same middle/$b profiles/$b" || echo "DIFFERENT middle/$b"; done
  cmp -s $U/a/conditional.py $TRY/free-mass-cover/recovery/conditional-pair/conditional.py && echo "same conditional.py" || echo DIFFERENT conditional.py
  cmp -s $U/a/pairs.py $TRY/free-mass-cover/fixedframe/paircover/verify.py && echo "same pairs.py = fixedframe/paircover/verify.py" || echo DIFFERENT pairs.py
  cmp -s $U/a/star_base.py $TRY/joint-certificates/qutrit-moments/check.py && echo "same star_base.py = joint-certificates/qutrit-moments/check.py" || echo DIFFERENT star_base.py
  cmp -s $U/a/previous.py $U/b/verify.py && echo "same previous.py = verify_polar_extension.pyz:verify.py" || echo DIFFERENT previous.py
  for f in $U/a/upper/*.json; do b=$(basename $f); cmp -s $f $U/b/profiles/$b && echo "same upper/$b = verify_polar_extension.pyz:profiles/$b" || echo "DIFFERENT upper/$b"; done
  for f in Conditional-pair.md; do cmp -s $U/a/$f $TRY/free-mass-cover/recovery/conditional-pair/$f && echo "same $f"; done
  cmp -s $U/a/Polar-pairs.md $TRY/free-mass-cover/recovery/Polar-pairs.md && echo "same Polar-pairs.md"
  cmp -s $U/a/Pair-cover.md $TRY/free-mass-cover/fixedframe/paircover/Pair-cover.md && echo "same Pair-cover.md"
  echo "## loose profiles directory listing"
  ls $TRY/free-mass-cover/recovery/conditional-pair/profiles
  echo "## archived replay transcript vs this replay (diff of stdout; empty means identical)"
  diff $TRY/free-mass-cover/recovery/conditional-pair/replay.txt $S/main_replay.stdout && echo "identical"
} > $LOG/provenance.log 2>&1
echo finished
