from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbits import *
def rounded(t,den,fac=10**14):
    a,b=interval(t);p,q=interval(den)
    assert p>0
    l=min(a/p,a/q);u=max(b/p,b/q)
    x=round(fac*l)
    assert x-1<=l*fac<=u*fac<=x+1
    return x
def cone():
    N,L=gradients()
    piv=list(pivots(N))
    assert len(piv)==28
    X=[[0]*72 for _ in range(72)]
    classes=orbits()
    for i,c in [(1,1634),(9,2332),(11,3528)]:
        k,entries=classes[i]
        assert 6%k==0
        for a,b in entries:X[a][b]+=c*(6//k)
    assert all(sum(r)==44964 for r in X)
    assert all(X[i][j]==X[j][i]>=0 for i in range(72)for j in range(72))
    # M=-N X N-600 L N. On the independent columns it must be positive.
    U=[N[i]for i in piv]
    V=[[total(mul((a,0,0),b)for b,a in zip(w,r)if a)for r in X] for w in U]
    D=mul(L,L)
    H=[]
    for j,w in enumerate(V):
        row=[]
        for i in range(j+1):
            t=neg(total([*(mul(a,b)for a,b in zip(w,U[i])),mul(mul((600,0,0),L),N[piv[i]][piv[j]])]))
            row.append(rounded(t,D)-28*(i==j))
        H.append(row)
    assert inertia(H)==(28,0)
    assert F(44964,600)<75
    print("28 independent directions, nonnegative matrix row sum",F(44964,600))
    print("directional lower bound 1/sqrt(5400)")
    print("PASS")
if __name__=="__main__":cone()
