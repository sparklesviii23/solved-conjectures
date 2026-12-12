#!/bin/zsh
# usage: corrupt.sh NAME src test verifier [verifier-args-after-file...]
S=/private/tmp/claude-501/s/255504328223/scratchpad/qutrit1925
L=/Users/vii/Projects/harness/proof-harness/n22-formalization/research/hesse-n22/n22-package/replay/agent-logs/qutrit1925
name=$1; src=$2; test=$3; ver=$4; shift 4
d=$S/runs/$name; rm -rf $d; mkdir -p $d/data $d/run
{
echo "# corruption test $name: source $src"
python3 -ISB $S/tools/corrupt.py $src $d/data/bad.gz $test 2>&1
echo "# command: cd <empty dir> && /usr/bin/time -l python3 -ISB $ver <copy>/bad.gz $*"
cd $d/run
/usr/bin/time -l python3 -ISB $ver $d/data/bad.gz "$@" 2>&1 | grep -vE "^ +[0-9]+  (average|page|swaps|block|messages|signals|voluntary|involuntary|instructions|cycles)"
echo "# exit code: ${pipestatus[1]}"
echo "# end: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
} > $L/$name.log 2>&1
rm -rf $d/data
