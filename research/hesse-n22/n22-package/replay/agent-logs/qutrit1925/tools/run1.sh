#!/bin/zsh
# usage: run1.sh NAME script args...
S=/private/tmp/claude-501/s/255504328223/scratchpad/qutrit1925
L=/Users/vii/Projects/harness/proof-harness/n22-formalization/research/hesse-n22/n22-package/replay/agent-logs/qutrit1925
name=$1; shift
d=$S/runs/$name; rm -rf $d; mkdir -p $d; cd $d
{
echo "# command: cd <empty dir> && /usr/bin/time -l python3 -ISB $*"
echo "# python: $(python3 --version 2>&1)"
echo "# start: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
/usr/bin/time -l python3 -ISB "$@" 2>&1
rc=$?
echo "# exit code: $rc"
echo "# end: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "# dir contents after run: $(ls -A $d | tr '\n' ' ')"
} > $L/$name.log 2>&1
