# Replay: python3 -I hb3.py mon.txt  (and mon2.txt)
# For each non-monomial group: r=#Irr(G), monomial characters as vectors of multiplicities.
# Atoms (no smaller nonzero monomial character below) lie in the Hilbert basis; if #atoms > r then p > r.
# Otherwise the full Hilbert basis is computed by membership testing (memoised per group).
import re,sys,ast
from functools import lru_cache
t=open(sys.argv[1]).read().replace('\\\n','')
parts=re.split(r'^(\d+) (\d+)\s',t,flags=re.M)
bad=[]; cnt=0
for k in range(1,len(parts),3):
    n,i=parts[k],parts[k+1]
    mons=[tuple(v) for v in ast.literal_eval(parts[k+2].strip())]
    r=len(mons[0]); mons=sorted({m for m in mons if any(m)},key=sum)
    le=lambda a,b: all(x<=y for x,y in zip(a,b))
    atoms=[s for s in mons if not any(u!=s and le(u,s) for u in mons)]
    if len(atoms)>r: p='>='+str(len(atoms)); ok=True
    else:
        @lru_cache(None)
        def inM(v):
            if not any(v): return True
            return any(le(u,v) and inM(tuple(b-a for a,b in zip(u,v))) for u in mons)
        hb=[s for s in mons if not any(u!=s and le(u,s) and inM(tuple(b-a for a,b in zip(u,s))) for u in mons)]
        p=str(len(hb)); ok=len(hb)>r; inM.cache_clear()
    cnt+=1
    if not ok: bad.append((n,i,p,r))
    print(n,i,'r=',r,'p'+('' if p[0]=='>' else '=')+p,flush=True)
print('groups:',cnt,'non-monomial groups with p = r:',bad)
