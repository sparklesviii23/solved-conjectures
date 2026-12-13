"""Rational exclusion of sixteen balls in the space of residuals and costs."""
from pathlib import Path
from fractions import Fraction as Q
import json
assert __debug__
unit=10**11
V=Q(79313,100000)
alpha=(1-V)/3
cap=1/alpha-2
delta=Q(1,10**8)
N=range(6)
I=[[Q(i==j) for j in N]for i in N]
def fromlist(M):
    assert len(M)==18 and all(type(q)==int for q in M)
    A=[Q(x,unit)for x in M]
    return [[(-1 if i<3 and j>=3 else 1)*A[(i%3)*3+j%3+9*((i<3)!=(j<3))]for j in N]for i in N]
def add(A,B,c=1):return [[a+c*b for a,b in zip(r,s)]for r,s in zip(A,B)]
def mul(A,c):return [[c*x for x in r]for r in A]
def adj(A):return list(map(list,zip(*A)))
def prod(A,B):return [[sum(a*b for a,b in zip(r,s))for s in zip(*B)]for r in A]
def tr(A):return sum(A[i][i]for i in N)/2
def ct(A,B):return tr(prod(A,B))
def pd(A):
    assert A==adj(A)
    W=[r.copy()for r in A]
    for i in N:
        d=W[i][i]
        assert d>0
        for j in range(i+1,6):
            a=W[i][j]/d
            for k in range(j,6):W[j][k]-=a*W[i][k]
def bound(A,b):
    for c in (-1,1):pd(add(mul(I,b),A,c))
def check(d):
    i,j,k=(d[q]for q in ('i','j','k'))
    assert all(type(h)==int and h in range(3)for h in (i,j,k))
    A=list(map(fromlist,d["A"]));assert len(A)==3
    R,T,F=[fromlist(d[h])for h in ("R","T","F")]
    assert R==adj(R)
    w=Q(83,100)if i==j else Q(199,250)
    g=(w-V)/(3*w)
    assert 0<g<Q(1,50)
    C=[add(x,I,-g*tr(x))for x in A]
    for x in C:bound(x,2)
    m=tr(A[k])/cap
    assert 0<=m<=1
    t=Q(d["theta"],unit)
    assert 0<t<=2
    b,c=[Q(y,unit)for y in d["b"]]
    assert b*b+c*c<=4
    B=fromlist([d["b"][l]*int(i==j)for l in (0,1)for i in range(3)for j in range(3)])
    E=add(T,I,-1)
    pd(add(mul(I,g),prod(adj(E),E),-1))
    G=add(T,B,-1)
    H=add(prod(adj(G),G),prod(adj(T),T),-g)
    bound(H,16)
    S=add(I,prod(prod(T,R),adj(T)),-t)
    if any(v for r in F for v in r):pd(F)
    J=add(S,F,-1)
    pd(add(J,I,-8*delta))
    val=ct(C[i],F)+ct(C[j],J)+t*m*ct(R,H)
    assert val+256*delta<-Q(6,100000)
    return val
def run():
    data=json.loads(Path("cuts.json").read_text())
    assert len(data)==16
    vals=[check(d)for d in data]
    print("verified",len(vals),"radius",delta,"strict ceiling after perturbation",-Q(6,100000))
    print("largest central upper bound",max(vals))
    print("four outcomes",sum(d["i"]==d["j"]for d in data))
    print("PASS")
if __name__=="__main__":run()
