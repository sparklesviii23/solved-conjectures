# Analyse the projection P(G) of the monomial monoid onto the non-monomial irreducible coordinates S.
# Replay: python -I r2p_proj.py mon.txt mon2.txt > r2p_proj.log
import re,sys,ast
from fractions import Fraction
def parse(fn):
    t=open(fn).read().replace('\\\n','')
    parts=re.split(r'^(\d+) (\d+)\s',t,flags=re.M)
    for k in range(1,len(parts),3):
        yield int(parts[k]),int(parts[k+1]),[tuple(v) for v in ast.literal_eval(parts[k+2].strip())]
le=lambda a,b: all(x<=y for x,y in zip(a,b))
def atoms(vecs):
    vecs=sorted({v for v in vecs if any(v)},key=lambda v:(sum(v),v))
    at=[]
    from functools import lru_cache
    for s in vecs:
        gens=[u for u in vecs if u!=s and le(u,s)]
        @lru_cache(None)
        def rep(v,j):
            if not any(v): return True
            for jj in range(j,len(gens)):
                u=gens[jj]
                if le(u,v) and rep(tuple(b-a for a,b in zip(u,v)),jj): return True
            return False
        if not rep(s,0): at.append(s)
    return at
def rank(rows):
    M=[list(map(Fraction,r)) for r in rows]; rk=0
    if not M: return 0
    n=len(M[0])
    for c in range(n):
        p=next((i for i in range(rk,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]
        for i in range(len(M)):
            if i!=rk and M[i][c]!=0:
                f=M[i][c]/M[rk][c]; M[i]=[a-f*b for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
for fn in sys.argv[1:]:
  for n,i,raw in parse(fn):
    r=len(raw[0])
    unit={j for j in range(r) if tuple(1 if t==j else 0 for t in range(r)) in raw}
    S=[j for j in range(r) if j not in unit]
    proj={tuple(v[j] for j in S) for v in raw}
    at=atoms(proj)
    iso=[j for j in range(len(S)) if any(all((w[t]==0)==(t!=j) for t in range(len(S))) for w in proj)]
    print(n,i,'r',r,'s',len(S),'Patoms',len(at),'rank',rank(at),'free' if len(at)==len(S) else 'notfree','isolatable',len(iso),flush=True)
