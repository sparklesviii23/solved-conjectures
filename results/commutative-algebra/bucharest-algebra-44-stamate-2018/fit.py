# fit.py SHAPEFILE ENUMLOG CLASS_TAG : for each H of the given class (e.g. "t=2,B=1,5,6,2"),
# relabel variables so its Betti-degree shape equals the canonical one, and print the minimal
# binomials (one factorization per component, the one supported exactly on the component if any)
# in canonical order. Output lines: n(relabelled) ; binomials as exponent pairs.
import sys, itertools, collections
info={}
for line in open(sys.argv[2]):
    if line.startswith('NG '):
        p=line.split(); info[tuple(map(int,p[1:5]))]=p[7]+','+p[9]
want=sys.argv[3]
def relabel(pats,perm):
    mp=dict(zip('1234',perm)); L=[]
    for pat in pats:
        comps=sorted(''.join(sorted(mp[c] for c in comp)) for comp in pat.split('/'))
        L.append(('/'.join(comps),pat))
    return L
def canon(pats):
    best=None
    for perm in itertools.permutations('1234'):
        L=relabel(pats,perm); k=' '.join(sorted(x for x,_ in L))
        if best is None or k<best[0]: best=(k,perm)
    return best
def facts(g,s):
    out=[]
    for a in range(s//g[0]+1):
        for b in range((s-a*g[0])//g[1]+1):
            for c in range((s-a*g[0]-b*g[1])//g[2]+1):
                r=s-a*g[0]-b*g[1]-c*g[2]
                if r%g[3]==0: out.append((a,b,c,r//g[3]))
    return out
import os
MODE=os.environ.get('MODE','min')
def CHOOSE(c):
    if MODE=='min': return min(c)
    if MODE=='max': return max(c)
    if MODE=='rmin': return min(c,key=lambda u:u[::-1])
    if MODE=='rmax': return max(c,key=lambda u:u[::-1])
    if MODE=='deg': return min(c,key=lambda u:(sum(u),u))
shapes=collections.Counter()
for line in open(sys.argv[1]):
    a,b=line.split('|'); g=tuple(map(int,a.split()[1:5]))
    if info[g]!=want: continue
    items=[x.split(':') for x in b.split()]
    pats=[p for _,p in items]; k,perm=canon(pats)
    # perm maps old label i -> new label perm[i-1]
    newg=[0]*4
    for i in range(4): newg[int(perm[i])-1]=g[i]
    out=[]
    for (s,pat),(np_,_) in zip(items, relabel(pats,perm)):
        s=int(s); fs=facts(newg,s)
        # components in new labels
        comps=np_.split('/')
        rep=[]
        for comp in comps:
            cs=set(int(c)-1 for c in comp)
            cand=[u for u in fs if set(i for i in range(4) if u[i])==cs]
            if not cand: cand=[u for u in fs if set(i for i in range(4) if u[i])<=cs and u!=(0,0,0,0)]
            rep.append((comp,CHOOSE(cand)))
        out.append((np_,s,rep))
    out.sort()
    shapes[k]+=1
    print(newg,'#',' ; '.join(np_+'='+' - '.join(str(u) for _,u in rep) for np_,s,rep in out))
