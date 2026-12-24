# Usage: python -I r2c_cert.py FILE   (FILE: lines "n i [vectors]" as written by GAP; vectors may carry a degree list, see below)
# For each group: scan monomial characters in increasing size, decide atomicity (s is an atom iff s is not a sum of
# other monomial characters u <= s), and stop at the first atom that is linearly dependent on the earlier atoms.
# Output per group: the binomial relation  sum(L) = sum(R)  among distinct atoms (multisets, as vectors).
import re,sys,ast
from fractions import Fraction
from functools import lru_cache
t=open(sys.argv[1]).read().replace('\\\n','')
parts=re.split(r'^(\d+) (\d+)\s',t,flags=re.M)
le=lambda a,b: all(x<=y for x,y in zip(a,b))
def solve(A,v):
    # express v as rational combination of independent rows A; return coefficients or None
    m=len(A); n=len(v)
    M=[[Fraction(A[j][k]) for j in range(m)]+[Fraction(v[k])] for k in range(n)]
    piv=[];row=0
    for col in range(m):
        p=next((r for r in range(row,n) if M[r][col]!=0),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row]
        pv=M[row][col]; M[row]=[x/pv for x in M[row]]
        for r in range(n):
            if r!=row and M[r][col]!=0:
                f=M[r][col]; M[r]=[a-f*b for a,b in zip(M[r],M[row])]
        piv.append(col); row+=1
    if any(M[r][m]!=0 for r in range(row,n)): return None
    c=[Fraction(0)]*m
    for r,col in enumerate(piv): c[col]=M[r][m]
    return c
from math import lcm
for k in range(1,len(parts),3):
    n,i=parts[k],parts[k+1]
    raw=[tuple(v) for v in ast.literal_eval(parts[k+2].strip())]
    r=len(raw[0]); mons=sorted({m for m in raw if any(m)},key=lambda m:(sum(m),m))
    atoms=[]; rel=None
    for s in mons:
        gens=[u for u in mons if u!=s and le(u,s)]
        @lru_cache(None)
        def rep(v,j):
            if not any(v): return True
            for jj in range(j,len(gens)):
                u=gens[jj]
                if le(u,v) and rep(tuple(b-a for a,b in zip(u,v)),jj): return True
            return False
        isatom=not rep(s,0); rep.cache_clear()
        if not isatom: continue
        c=solve(atoms,s) if atoms else None
        if c is not None:
            D=lcm(*[x.denominator for x in c])
            L=[(D,s)]+[(-int(x*D),a) for x,a in zip(c,atoms) if x<0]
            R=[(int(x*D),a) for x,a in zip(c,atoms) if x>0]
            lhs=[sum(cf*a[j] for cf,a in L) for j in range(r)]; rhs=[sum(cf*a[j] for cf,a in R) for j in range(r)]
            assert lhs==rhs
            rel=(L,R); break
        atoms.append(s)
    if rel is None:
        print(n,i,'r=',r,'NO RELATION: atoms',len(atoms),flush=True); continue
    L,R=rel
    print(n,i,'r=',r,'atoms_before=',len(atoms),'shape',[c for c,_ in L],'=',[c for c,_ in R],'L',L,'R',R,flush=True)
