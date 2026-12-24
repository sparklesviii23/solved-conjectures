#!/bin/bash
# hsrun.sh r d : SAT search for an HS certificate, store it in cert/hs_r<r>_d<d>.txt, check it, delete the CNF
D=$(cd "$(dirname "$0")" && pwd); T=$TMPDIR
CAD=cadical
r=$1; d=$2; tag=r${r}_d${d}
start=$(date +%s)
$D/hs $r $d $T/$tag.map > $T/$tag.cnf 2> $T/$tag.err; cat $T/$tag.err
$CAD -q $T/$tag.cnf > $T/$tag.out; rc=$?; rm -f $T/$tag.cnf
echo "r=$r d=$d cadical rc=$rc ($(( $(date +%s) - start )) s)"
if [ $rc = 10 ]; then
  python3 -c "
import sys
mp=[l.split() for l in open('$T/$tag.map')]
tv=set()
for l in open('$T/$tag.out'):
    if l.startswith('v'):
        tv.update(int(t) for t in l.split()[1:] if int(t)>0)
with open('$D/cert/hs_$tag.txt','w') as f:
    for i,(F,G) in enumerate(mp,1):
        if i in tv and F!=G: f.write('%x %x\n'%(int(F),int(G)))
"
  $D/hschk $r $d $D/cert/hs_$tag.txt
fi
rm -f $T/$tag.map $T/$tag.out $T/$tag.err
