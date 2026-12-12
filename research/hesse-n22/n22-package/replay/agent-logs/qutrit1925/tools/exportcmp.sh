#!/bin/zsh
# usage: exportcmp.sh NAME kfile vfile
S=/private/tmp/claude-501/s/255504328223/scratchpad/qutrit1925
L=/Users/vii/Projects/harness/proof-harness/n22-formalization/research/hesse-n22/n22-package/replay/agent-logs/qutrit1925
name=$1; k=$2; v=$3
d=$S/runs/$name; rm -rf $d; mkdir -p $d; cd $d
{
echo "# command: cd <empty dir> && /usr/bin/time -l python3 -ISB $S/deps/qutrit-three-quarters/export.py $k local.gz"
echo "# (export.py is a byte-identical copy of TRY/qutrit-three-quarters/export.py placed next to its dependencies extracted from a8257b9)"
echo "# start: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
/usr/bin/time -l python3 -ISB $S/deps/qutrit-three-quarters/export.py $k local.gz 2>&1; echo "# exit code: $?"
echo "# compressed sha256 of export: $(shasum -a 256 local.gz | cut -c1-64)"
echo "# compressed sha256 of shipped: $(shasum -a 256 $v | cut -c1-64)"
echo "# command: python3 -ISB $S/tools/compare.py local.gz $v"
python3 -ISB $S/tools/compare.py local.gz $v 2>&1; echo "# exit code: $?"
echo "# end: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
rm -f local.gz
} > $L/$name.log 2>&1
