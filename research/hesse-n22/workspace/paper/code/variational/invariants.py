"""Exact trace/overlap spectra from a Gaussian-integer Parseval projector."""
from fractions import Fraction as F
from itertools import combinations
from geometry import det,adj,mm
from replay_h2 import total,mul,conj
def invariants(rec):
    f=rec['f'];n=len(f);T=list(map(list,zip(*f)))
    S=mm(T,adj(T));den,im=det(S);assert den>0 and not im
    cof=[]
    for i in range(3):
        row=[]
        for j in range(3):
            a,b=det([[S[k][l] for l in range(3) if l!=i] for k in range(3) if k!=j])
            row.append(((-1)**(i+j)*a,(-1)**(i+j)*b))
        cof.append(row)
    G=mm(mm(adj(T),cof),T);c=[F(G[i][i][0],den) for i in range(n)]
    assert sum(c)==3 and len(set(c))==n
    overlaps=[];edges=[]
    for i,j in combinations(range(n),2):
        a,b=G[i][j];q=F(a*a+b*b,den**2*c[i]*c[j]);assert 0<=q<=1
        overlaps.append(q)
        if q:edges.append((i,j))
    left=set(range(n));parts=[]
    while left:
        group={min(left)}
        for _ in range(n):
            for i,j in edges:
                if i in group or j in group:group.update((i,j))
        parts.append(sorted(group));left-=group
    return dict(trace=list(map(str,c)),overlap=list(map(str,sorted(overlaps))),components=parts,permutation_group_order=1)
