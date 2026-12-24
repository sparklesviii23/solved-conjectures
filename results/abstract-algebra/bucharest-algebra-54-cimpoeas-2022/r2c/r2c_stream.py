# Usage: gap -q ... r2c_scan.g | python -I r2c_stream.py
# Reads the r2c_scan.g stream. For each directly computed group: decides the atoms (Hilbert basis elements) of M(G)
# in increasing character degree, stops at the first atom linearly dependent on earlier atoms and prints the
# binomial relation  sum_L c*atom = sum_R c*atom  (certificate of I_G != 0). If no dependent atom exists the
# atoms are linearly independent, so p = r and I_G = 0: printed as COUNTEREXAMPLE.
# Atom notation: chi_j = j-th irreducible (GAP Irr order, 1-based), d=degree; "*" marks non-monomial irreducibles.
import sys,ast
from fractions import Fraction
from functools import lru_cache
from math import lcm
le=lambda a,b: all(x<=y for x,y in zip(a,b))
def solve(A,v):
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
def name(v,degs,nonmon):
    return '+'.join((str(c) if c>1 else '')+'x%d(%d%s)'%(j+1,degs[j],'*' if j in nonmon else '') for j,c in enumerate(v) if c)
def process(n,i,degs,V):
    r=len(degs); H={tuple(v):h for v,h in V}
    deg=lambda v: sum(a*b for a,b in zip(v,degs))
    mons=sorted({m for m in H if any(m)},key=lambda m:(deg(m),m))
    monset=set(mons)
    nonmon=[j for j in range(r) if tuple(1 if k==j else 0 for k in range(r)) not in monset]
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
            assert [sum(cf*a[j] for cf,a in L) for j in range(r)]==[sum(cf*a[j] for cf,a in R) for j in range(r)]
            rel=(L,R); break
        atoms.append(s)
    nm='nonmon=['+','.join('x%d(%d)'%(j+1,degs[j]) for j in nonmon)+']'
    if rel is None:
        print('COUNTEREXAMPLE',n,i,'r=',r,'atoms=',len(atoms),nm,flush=True); return
    L,R=rel
    f=lambda S:' + '.join('%s[%s |H|=%d]'%(str(c)+'*' if c>1 else '',name(a,degs,nonmon),H[a]) for c,a in S)
    print('C',n,i,'r=',r,nm,'shape',[c for c,_ in L],'=',[c for c,_ in R],'::',f(L),' == ',f(R),flush=True)
cur=None
for line in sys.stdin:
    line=line.rstrip('\n')
    if not line: continue
    tag=line[0]
    if tag=='G': cur=line.split()[1:3]
    elif tag=='D': degs=ast.literal_eval(line[2:])
    elif tag=='V': process(cur[0],cur[1],degs,ast.literal_eval(line[2:]))
    elif tag in 'QT': print(line,flush=True)
    else: print('#',line,flush=True)
