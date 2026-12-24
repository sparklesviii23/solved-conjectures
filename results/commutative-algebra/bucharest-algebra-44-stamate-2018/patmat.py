# patmat.py : which canonical Betti-degree shapes arise as I_2 of a 2x4 (or 2x3 + pure binomial)
# matrix whose entries are powers of single variables (supports only).
import itertools
def canon(pats):
    best=None
    for perm in itertools.permutations('1234'):
        mp=dict(zip('1234',perm)); L=[]
        for pat in pats:
            comps=sorted(''.join(sorted(mp[c] for c in comp)) for comp in pat.split('/'))
            L.append('/'.join(comps))
        k=' '.join(sorted(L))
        if best is None or k<best: best=k
    return best
res={}
for ent in itertools.product('1234',repeat=8):
    top,bot=ent[:4],ent[4:]
    if set(ent)!=set('1234'): continue
    pats=[]; ok=True
    for c1,c2 in itertools.combinations(range(4),2):
        U={top[c1],bot[c2]}; V={top[c2],bot[c1]}
        if U&V: ok=False;break
        pats.append(''.join(sorted(U))+'/'+''.join(sorted(V)))
    if not ok: continue
    k=canon(pats); res.setdefault(k,top+bot)
for k,v in sorted(res.items()): print(k,'  e.g.',''.join(v[:4]),''.join(v[4:]))
