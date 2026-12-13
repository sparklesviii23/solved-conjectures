from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-hesse-six-labels'))
from proof import *
from weights import solve
from math import lcm
assert __debug__
def distributions():
    W=calc()
    r=lcm(*(x.denominator for v in W.values()for x in v))
    z={g:tuple(int(c*r)for c in h)for g,h in W.items()}
    perms={image(base,p):p for p in affine_maps()}
    return {S:{image(g,p):v for g,v in z.items()}for S,p in perms.items()},r
def gradients():
    C,E,R,D=tables()
    C0,r=distributions()
    points=[]
    for S,w0 in C0.items():
        P0={}
        for i in S:
            M=matrix(lambda a,b:sum(A(h)*R[J][i][a][b]for J,h in w0.items()if i in J))
            h=sum(A(c)for J,c in w0.items()if i in J)
            assert interval(h.real())[1]<F(3,5)*r
            B=mm(mm(Q[i],M),P[i])
            G=matrix(lambda a,b:B[a][b]+B[b][a].bar())
            L=inner(G,G)
            assert interval(L.real())[1]*50<interval((16*(r**2)*D*D).real())[0]
            P0[i]=G
        # The total first variation against a common unitary is zero.
        pairs=[(mm(P[i],g),mm(g,P[i]))for i,g in P0.items()]
        assert all(sum(a[j][k]-b[j][k]for a,b in pairs).zero()for j in ix for k in ix)
        points.append(P0)
    assert len(points)==72
    for i in labels:
        assert all(sum(g[i][a][b]for g in points if i in g).zero()for a in ix for b in ix)
    L=(16*(r**2)*D*D).real()
    N=[]
    for j,p in enumerate(points):
        row=[]
        for i,q in enumerate(points):
            row.append(N[i][j]if i<j else sum(inner(p[a],q[a])for a in p.keys()&q.keys()).real())
        N.append(row)
    return N,L
def total(seq):return tuple(map(sum,zip(*seq)))
def mult(M,N):
    B=list(zip(*N))
    return [[total(mul(x,y)for x,y in zip(r,c))for c in B]for r in M]
def tr(M):return total(r[i]for i,r in enumerate(M))
def constant_diagonal(M):
    assert len(set(r[i]for i,r in enumerate(M)))==1
def run():
    N,L=gradients()
    r=rk(N)
    assert r==28
    B=mult(N,N)
    C=mult(N,B)
    D=mult(N,C)
    for K in (N,B,C):constant_diagonal(K)
    inds=list(pivots([[N[0][i],B[0][i],C[0][i]] for i in range(72)]))
    assert len(inds)==3
    T0=[]
    for i in inds:
        data=[mul(M[0][i],e)for M in (N,B,C)for e in ((1,0,0),(0,1,0),(0,0,1))]
        for k,row in enumerate(zip(*data)):T0.append([*row,D[0][i][k]])
    p=solve(T0)
    m=lcm(*(x.denominator for x in p))
    c,b,a=[tuple(int(x*m)for x in p[j:j+3])for j in (0,3,6)]
    for i in range(72):
        for j in range(72):
            assert total((mul(c,N[i][j]),mul(b,B[i][j]),mul(a,C[i][j])))==tuple(x*m for x in D[i][j])
    # K=N/L.  On the range of N, c*N^(-1)=m*N^2-a*N-b*Id.
    t=total((mul((m,0,0),tr(B)),neg(mul(a,tr(N))),neg(mul((r,0,0),b))))
    A0=mul(L,t)
    l,h=interval(A0);s,u=interval(c)
    assert 0<l and 0<s and h<360*s
    print("rank",r,"trace of inverse on range in",F(l,u).__float__(),F(h,s).__float__())
    print("constant diagonal less than 5, mean zero, maximal block squared norm below 1/50")
    print("PASS")
if __name__=="__main__":run()
