"""Type-level check of the shift model for non-unital several-colour solutions (exploration).
Usage: python nonunital_type_check.py p n C. Prints, per solution, whether on non-null points
(1) the induced relation is a preorder, (2) the shift formulas give the types, (3) up-sets are chains."""
import sys, itertools
exec(open('several_colours_search.py').read().split("print(p,n,C")[0])
def typ(u):
    d,e,k=u
    return 'A' if d and e else ('Bd' if d else ('Be' if e else 'N'))
pts=[(u,g) for u in range(C) for g in range(n)]
def arr(P,Q): return ((Q[1]-P[1])%n, P[0], Q[0])
bits={'A':(0,0),'Bd':(0,1),'Be':(1,0),'N':(1,1)}
from collections import Counter
f=Counter()
for s in sols:
    m={a:s[idx[a]] for a in arrows}
    T=lambda P,Q: typ(m[arr(P,Q)])
    Dr=lambda P,Q: T(P,Q) in ('A','Bd'); Er=lambda P,Q: T(P,Q) in ('A','Be')
    b={P:bits[T(P,P)] for P in pts}
    nn=[P for P in pts if b[P]!=(1,1)]
    le=lambda P,Q: Dr(P,Q) or Er(Q,P) or P==Q
    lt=lambda P,Q: le(P,Q) and not le(Q,P); eq=lambda P,Q: le(P,Q) and le(Q,P)
    ok1=all(not(le(P,Q) and le(Q,R)) or le(P,R) for P,Q,R in itertools.product(nn,repeat=3))
    ok2=all(((lt(P,Q) or (eq(P,Q) and b[P][0]==0 and b[Q][0]==0))==Dr(P,Q)) and ((lt(Q,P) or (eq(P,Q) and b[P][1]==0 and b[Q][1]==0))==Er(P,Q)) for P,Q in itertools.product(nn,repeat=2))
    ok3=all(not(le(Q,P) and le(Q,R)) or le(P,R) or le(R,P) for P,Q,R in itertools.product(nn,repeat=3))
    f[(ok1,ok2,ok3)]+=1
print(p,n,C,dict(f))
