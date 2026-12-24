# cover.py CHKFILE SHAPEFILE ENUMLOG : which enumerated type-3 NG non-AS semigroups (by shape) are
# hit by NG candidates in CHKFILE; prints counts per shape and param stats of NG hits.
import sys, itertools, collections
exec(open('canon_lib.py').read())
hit={}
for line in open(sys.argv[1]):
    if ' NG ' not in line: continue
    a,b=line.split('|'); p=a.split(); g=tuple(sorted(map(int,p[:4]))); hit.setdefault(g,p[4:])
info={}
for line in open(sys.argv[3]):
    if line.startswith('NG '):
        p=line.split(); info[tuple(map(int,p[1:5]))]=p[7]
cnt=collections.Counter(); tot=collections.Counter()
for line in open(sys.argv[2]):
    a,b=line.split('|'); g=tuple(map(int,a.split()[1:5]))
    if info[g]!='t=3': continue
    k=canon([x.split(':')[1] for x in b.split()])
    tot[k]+=1
    if g in hit: cnt[k]+=1
for k in sorted(tot,key=lambda k:-tot[k]): print(tot[k],cnt[k],k)
print('NG hits total', len(hit))
