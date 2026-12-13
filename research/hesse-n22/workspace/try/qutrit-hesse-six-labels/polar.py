"""Exact compressed Hesse polar data and the first variation equations."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-hesse-local'))
from verify import *
from itertools import product
assert __debug__
labels=tuple(range(9))
def twist(a,j):return a[j:]+a[:j]
def vectors():
    for j in ix:
        for root in (O,w,w*w):
            yield twist([O,-root,A(0)],j),twist([O,root,A(0)],j),twist([A(0),A(0),O],j)
lines=list(vectors())
P=[outer(x)for x,b,c in lines]
Q=[matrix(lambda i,j:2*I[i][j]-p[i][j])for p in P]
def form(u,v):return matrix(lambda i,j:u[i]*v[j].bar())
def support(i):
    _,u,v=lines[i]
    L=form(u,v);R=star(L)
    return [outer(u),outer(v),matrix(lambda a,b:L[a][b]+R[a][b]),
            matrix(lambda a,b:(O+2*w)*(L[a][b]-R[a][b]))]
cost=[support(j)for j in labels]
def positive(z):return interval(z.real())[0]>0
def coeffs(W):
    for i in ix:yield W[i][i].real()
    for i,j in combinations(ix,2):yield W[i][j].x;yield W[i][j].y
def affine(J):
    return sum(i//3 for i in J)%3==0 and sum(i%3 for i in J)%3==0
def mixed(Y,u,v,M):
    return sum(Y[i][u].bar()*M[i][j]*Y[j][v]for i in ix for j in ix)
@lru_cache(None)
def tables():
    columns={};eq={};kernels={};common=None
    for J in combinations(labels,3):
        V=matrix(lambda i,j:lines[J[j]][0][i])
        H=mm(star(V),V)
        assert det(H).zero()==affine(J)
        if affine(J):continue
        assert (det(H)-3).zero()
        B=matrix(lambda i,j:4*H[i][j]+(T-6)*I[i][j])
        C=matrix(lambda i,j:4*H[i][j]+4*(T-3)*I[i][j])
        Y=mm(mm(V,C),adj(B))
        D=2*T*det(B)*det(B)
        assert positive(D)
        if common is None:common=D
        assert (D-common).zero()
        YY=mm(star(Y),Y)
        assert all((YY[i][j]-D*I[i][j]).zero()for i in ix for j in ix)
        M=mm(star(Y),V)
        assert all((M[i][j]-M[j][i].bar()).zero()for i in ix for j in ix)
        d=M[0][0]
        assert all((M[i][i]-d).zero()for i in ix)
        assert positive(d) and positive(d*d-M[0][1]*M[1][0]) and positive(det(M))
        assert (9*d*d-2*T*D).zero()
        maps={};K={}
        for h,l in enumerate(J):
            R=outer([Y[i][h]for i in ix])
            W=matrix(lambda i,j:18*R[i][j]-(-T+9)*D*I[i][j])
            U=mm(mm(Q[l],W),Q[l])
            assert trace(U).zero()
            maps[l]=tuple(coeffs(U))
            K[l]=R
        columns[J]=maps;kernels[J]=K
        rows=[]
        for i,j in combinations(ix,2):
            R={}
            for h,sgn in [(i,1),(j,-1)]:
                R[J[h]]=tuple(sgn*mixed(Y,i,j,X)for X in cost[J[h]])
            rows.append(R)
        eq[J]=rows
    assert len(columns)==72
    return columns,eq,kernels,common
if __name__=="__main__":
    C,E,R,D=tables()
    print("verified independent triples",len(C),"dependent triples",84-len(C))
    print("scale",D.real())
