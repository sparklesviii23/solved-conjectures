# canon.py SHAPEFILE ENUMLOG : canonical Betti-degree component shapes (up to S4) per class
import sys, itertools, collections
info={}
for line in open(sys.argv[2]):
    if line.startswith('NG '):
        p=line.split(); info[tuple(map(int,p[1:5]))]=(p[7],p[9])
def canon(pats):
    best=None
    for perm in itertools.permutations('1234'):
        mp=dict(zip('1234',perm))
        L=[]
        for pat in pats:
            comps=sorted(''.join(sorted(mp[c] for c in comp)) for comp in pat.split('/'))
            L.append('/'.join(comps))
        k=' '.join(sorted(L))
        if best is None or k<best: best=k
    return best
cnt=collections.Counter(); ex={}
for line in open(sys.argv[1]):
    a,b=line.split('|'); g=tuple(map(int,a.split()[1:5]))
    pats=[x.split(':')[1] for x in b.split()]
    k=(info[g],canon(pats)); cnt[k]+=1; ex.setdefault(k,[]).append(g)
for k,v in sorted(cnt.items()): print(v,k[0],k[1],ex[k][:2])
print(len(cnt),'shapes')
