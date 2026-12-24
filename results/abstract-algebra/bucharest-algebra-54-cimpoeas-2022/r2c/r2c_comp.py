# Usage: python -I r2c_comp.py < stream   (G/D/V stream from r2c_emit.g)
# Companion test. For a non-monomial chi let C(chi) = {alpha in M(G): chi not in supp(alpha), chi+alpha in M(G)}.
# Lemma: if I_G = 0 then there is gamma with chi+gamma an atom and alpha-gamma in M(G)+{0} for all alpha in C(chi).
# Here alpha runs over a finite part of C(chi): alpha in A1 = monomial characters and sums of two of them.
# Prints, per group, the non-monomial chi for which no such gamma exists (each gives I_G != 0, with the two or
# more alphas that rule out every candidate gamma), or "none".
import sys,ast
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
le=lambda a,b: all(x<=y for x,y in zip(a,b))
def process(nm,degs,V):
    r=len(degs); mons=sorted({tuple(v) for v,h in V if any(v)},key=lambda m:(sum(m),m))
    monset=set(mons)
    @lru_cache(None)
    def inM(v,j=0):
        if not any(v): return True
        for jj in range(j,len(mons)):
            u=mons[jj]
            if le(u,v) and inM(tuple(b-a for a,b in zip(u,v)),jj): return True
        return False
    def isatom(v):
        gens=[u for u in mons if u!=v and le(u,v)]
        @lru_cache(None)
        def rep(w,j):
            if not any(w): return True
            for jj in range(j,len(gens)):
                u=gens[jj]
                if le(u,w) and rep(tuple(b-a for a,b in zip(u,w)),jj): return True
            return False
        return v in monset and not rep(v,0)
    nonmon=[j for j in range(r) if tuple(1 if k==j else 0 for k in range(r)) not in monset]
    hits=[]
    for c in nonmon:
        e=tuple(1 if k==c else 0 for k in range(r))
        base=[m for m in mons if m[c]==0]
        if len(base)>400: base=base[:400]
        al=set(base)|{tuple(a+b for a,b in zip(x,y)) for x,y in cwr(base[:120],2)}
        C=[a for a in al if inM(tuple(x+y for x,y in zip(a,e)))]
        if not C: continue
        # candidate gammas: chi+gamma an atom with gamma <= every alpha in C
        mn=tuple(min(a[k] for a in C) for k in range(r))
        cands=[m for m in mons if m[c]==1 and le(tuple(m[k]-e[k] for k in range(r)),mn) and isatom(m)]
        ok=[g for g in cands if all(inM(tuple(a[k]-g[k]+e[k] for k in range(r))) for a in C)]
        if not ok: hits.append((c,len(C),len(cands)))
    print('K',nm,'r=',r,'nonmon=',len(nonmon),'companion-certified chi:',['x%d(%d)'%(c+1,degs[c]) for c,_,_ in hits] or 'none',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
