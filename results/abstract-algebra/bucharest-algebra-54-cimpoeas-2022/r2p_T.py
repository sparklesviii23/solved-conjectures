# Test the necessary condition (T) of Lemma 3 in proof_r2.md:
# if M(G) is free then m - <m,1>*1 lies in M(G) for every monomial character m.
# Coordinate 0 is the trivial character (GAP orders Irr(G) with the trivial character first).
# Replay: python -I r2p_T.py mon.txt mon2.txt > r2p_T.log
import re,sys,ast
from functools import lru_cache
def parse(fn):
    t=open(fn).read().replace('\\\n','')
    parts=re.split(r'^(\d+) (\d+)\s',t,flags=re.M)
    for k in range(1,len(parts),3):
        yield int(parts[k]),int(parts[k+1]),[tuple(v) for v in ast.literal_eval(parts[k+2].strip())]
le=lambda a,b: all(x<=y for x,y in zip(a,b))
for fn in sys.argv[1:]:
  for n,i,raw in parse(fn):
    mons=sorted({m for m in raw if any(m)},key=lambda m:(sum(m),m))
    def inM(v):
        gens=[u for u in mons if le(u,v)]
        @lru_cache(None)
        def rep(v,j):
            if not any(v): return True
            for jj in range(j,len(gens)):
                u=gens[jj]
                if le(u,v) and rep(tuple(b-a for a,b in zip(u,v)),jj): return True
            return False
        return rep(v,0)
    wit=None
    for m in mons:
        if m[0]>=1 and sum(m)>m[0]:
            w=(0,)+m[1:]
            if not inM(w): wit=m; break
    print(n,i,'T-fails' if wit else 'T-holds',wit if wit else '',flush=True)
