"""Exhaustive check of the unital several-colour theorem (paper.tex, Theorem 3).
Usage: python unital_several_colours.py p n C   (field GF(p), spectral group Z/n, C colours)
Enumerates every assignment with identity unit loops and compares "solves Eqs. (5)-(9)" with the
axioms of Theorem 3 (G-invariant preorder with chain up-sets, functor phi, kappa labels)."""
import sys, itertools
exec(open('several_colours_search.py').read().split("print(p,n,C")[0].replace("bt(0)\n",""))
def typ(u):
    d,e,k=u
    return 'A' if d and e else ('Bd' if d else ('Be' if e else 'N'))
I=(1,1,0)
pts=[(u,g) for u in range(C) for g in range(n)]
def arr(P,Q): return ((Q[1]-P[1])%n, P[0], Q[0])
def norm(v):
    i=next(j for j in range(3) if v[j]%p); inv=pow(v[i]%p,p-2,p); return tuple(x*inv%p for x in v)
def mul(M2,M1):
    d1,e1,k1=M1; d2,e2,k2=M2; return (d2*d1%p,e2*e1%p,(d1*k2+e2*k1)%p)
def axioms(m):
    T=lambda P,Q: typ(m[arr(P,Q)])
    if any(m[(0,u,u)]!=I for u in range(C)): return False
    R=lambda P,Q: T(P,Q) in ('A','Bd')
    for P in pts:
        for Q in pts:
            t,s=T(P,Q),T(Q,P)
            if (t,s) not in {('A','A'),('Bd','Be'),('Be','Bd'),('N','N')}: return False
    for P,Q,S in itertools.product(pts,repeat=3):
        if R(P,Q) and R(Q,S) and not R(P,S): return False                 # transitive
        if R(Q,P) and R(Q,S) and not (R(P,S) or R(S,P)): return False     # up-sets are chains
        # phi functor on equivalence classes
        if T(P,Q)=='A' and T(Q,S)=='A' and norm(mul(m[arr(Q,S)],m[arr(P,Q)]))!=m[arr(P,S)]: return False
    kap=lambda P,Q: m[arr(P,Q)][2]   # Bd(kappa) value
    for P,Q in itertools.product(pts,repeat=2):
        if T(P,Q)=='Bd' and m[arr(Q,P)]!=(0,1,(-kap(P,Q))%p): return False
    for P,Q,S in itertools.product(pts,repeat=3):
        if T(P,Q)=='Bd' and T(Q,S)=='Bd' and kap(P,S)!=kap(Q,S): return False   # K1
        if T(P,Q)=='A' and T(Q,S)=='Bd' and kap(P,S)!=kap(Q,S): return False    # K2 source
        if T(P,Q)=='Bd' and T(Q,S)=='A':                                         # K2 target
            a,c,b=m[arr(Q,S)]
            if (c*kap(P,Q)+b)*pow(a,p-2,p)%p!=kap(P,S): return False
    return True
# enumerate all unital assignments, compare solution check with axioms
nonloop=[a for a in arrows if not (a[0]==0 and a[1]==a[2])]
mism=0; nsol=0; nax=0
for vals in itertools.product(allowed,repeat=len(nonloop)):
    m={a:I for a in arrows if a[0]==0 and a[1]==a[2]}
    m.update(dict(zip(nonloop,vals)))
    sol=all(ok(m[arrows[c[0]]],m[arrows[c[1]]],m[arrows[c[2]]]) for c in cons)
    ax=axioms(m)
    nsol+=sol; nax+=ax; mism+= sol!=ax
print(p,n,C,'unital solutions',nsol,'structures',nax,'mismatches',mism)
