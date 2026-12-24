# Usage: python -I r2c_full.py < stream   (G/D/V stream from r2c_scan.g or r2c_emit.g; G line "G name...")
# Full Hilbert basis (atoms) of M(G); prints p, r, and searches binomials of the shape a+b=c+d among atoms
# (two distinct pairs of atoms with equal sums); also prints the atoms of the projection P(G) to the
# non-monomial coordinates.  Atom notation as in r2c_stream.py.
import sys,ast
from functools import lru_cache
le=lambda a,b: all(x<=y for x,y in zip(a,b))
def atoms_of(mons):
    mons=sorted(mons,key=lambda m:(sum(m),m)); out=[]
    for s in mons:
        gens=[u for u in mons if u!=s and le(u,s)]
        @lru_cache(None)
        def rep(v,j):
            if not any(v): return True
            for jj in range(j,len(gens)):
                u=gens[jj]
                if le(u,v) and rep(tuple(b-a for a,b in zip(u,v)),jj): return True
            return False
        if not rep(s,0): out.append(s)
        rep.cache_clear()
    return out
def name(v,degs,nonmon):
    return '+'.join((str(c) if c>1 else '')+'x%d(%d%s)'%(j+1,degs[j],'*' if j in nonmon else '') for j,c in enumerate(v) if c)
def process(nm,degs,V):
    r=len(degs); mons={tuple(v) for v,h in V if any(v)}
    nonmon=[j for j in range(r) if tuple(1 if k==j else 0 for k in range(r)) not in mons]
    A=atoms_of(mons); p=len(A)
    sums={}; rel=None
    deg=lambda v: sum(a*b for a,b in zip(v,degs))
    A.sort(key=lambda v:(deg(v),v))
    for x in range(p):
        for y in range(x,p):
            s=tuple(a+b for a,b in zip(A[x],A[y]))
            if s in sums and rel is None: rel=(sums[s],(x,y))
            sums.setdefault(s,(x,y))
        if rel: break
    P=atoms_of({tuple(v[j] for j in nonmon) for v in mons if any(v[j] for j in nonmon)})
    print('F',nm,'r=',r,'p=',p,'n_nonmon=',len(nonmon),'p_proj=',len(P),
          'degs_nonmon=',[degs[j] for j in nonmon],flush=True)
    if rel:
        (a,b),(c,d)=rel
        print('  2x2:',name(A[a],degs,nonmon),'+',name(A[b],degs,nonmon),'==',name(A[c],degs,nonmon),'+',name(A[d],degs,nonmon),flush=True)
    else: print('  2x2: none',flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if line.startswith('G '): cur=line[2:]
    elif line.startswith('D '): degs=ast.literal_eval(line[2:])
    elif line.startswith('V '): process(cur,degs,ast.literal_eval(line[2:]))
    elif line.startswith('T '): print(line,flush=True)
