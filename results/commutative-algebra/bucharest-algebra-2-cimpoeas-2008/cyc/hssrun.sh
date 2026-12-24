#!/bin/bash
# hssrun.sh r d step maxgaps : symmetric HS SAT search; certificate = orbit representatives (hex "F G"),
# stored in cert/hs_r<r>_d<d>_s<step>.txt and checked by hschk after expanding the rotation orbits.
D=$(cd "$(dirname "$0")" && pwd); T=$TMPDIR
CAD=cadical
r=$1; d=$2; st=$3; mg=$4; tag=hss_r${r}_d${d}_s${st}
start=$(date +%s)
$D/hss $r $d $st $mg $T/$tag.map > $T/$tag.cnf 2> $T/$tag.err; cat $T/$tag.err
$CAD -q $T/$tag.cnf > $T/$tag.out; rc=$?; rm -f $T/$tag.cnf
echo "r=$r d=$d step=$st maxgaps=$mg cadical rc=$rc ($(( $(date +%s) - start )) s)"
if [ $rc = 10 ]; then
  python3 -c "
mp=[l.split() for l in open('$T/$tag.map')]
tv=set()
for l in open('$T/$tag.out'):
    if l.startswith('v'):
        tv.update(int(t) for t in l.split()[1:] if int(t)>0)
with open('$D/cert/hs_r${r}_d${d}_s${st}.txt','w') as f:
    for i,(F,G) in enumerate(mp,1):
        if i in tv and F!=G: f.write(F+' '+G+'\n')
"
  $D/hschk $r $d $D/cert/hs_r${r}_d${d}_s${st}.txt $st
fi
rm -f $T/$tag.map $T/$tag.out $T/$tag.err
