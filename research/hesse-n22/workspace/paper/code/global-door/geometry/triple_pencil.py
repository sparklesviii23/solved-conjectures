"""Rational planar certificate for the 3-column Hesse support test, including ties."""
from fractions import Fraction as Q
from itertools import permutations, combinations
from math import comb
from pathlib import Path
import json
from functools import lru_cache

def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def sub(a,b):return add(a,neg(b))
def mul(a,b):return a[0]*b[0]-a[1]*b[1], a[1]*b[0]+a[0]*b[1]-a[1]*b[1]
def conj(a):return a[0]-a[1],-a[1]
def times(a,t):return a[0]*t,a[1]*t

def det(M):
    n=len(M)
    value=(0,0)
    for perm in permutations(range(n)):
        p=(-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n)),0
        for i,j in enumerate(perm):p=mul(p,M[i][j])
        value=add(value,p)
    return value

def adj(M):
    n=len(M)
    return [[times(det([[M[a][b] for b in range(n) if b!=i] for a in range(n) if a!=j]),(-1)**(i+j))
            for j in range(n)] for i in range(n)]

def differences(a,b):
    return [[sub(x,y) for x,y in zip(r,s)] for r,s in zip(a,b)]
def hesse():
    rays=[]
    for shift in range(3):
        for w in ((1,0),(0,1),(-1,-1)):
            r=[(0,0),(1,0),neg(w)]
            r=r[shift:]+r[:shift]
            rays.append(r)
    inner=lambda a,b:sum_pairs(mul(conj(x),y) for x,y in zip(a,b))
    assert all(mul(z,conj(z))==(1,0) for i,j in combinations(range(9),2) for z in [inner(rays[i],rays[j])])
    types={}
    for i,j,k in combinations(range(9),3):
        z=mul(mul(inner(rays[i],rays[j]),inner(rays[j],rays[k])),inner(rays[k],rays[i]))
        key=tuple(sorted((z,conj(z))))
        types[key]=types.get(key,0)+1
    assert sorted(types.values())==[12,72]
    assert det([rays[x] for x in (0,1,3)])!=(0,0)
    assert all((det([rays[i],rays[j],rays[k]])==(0,0))==
               (mul(mul(inner(rays[i],rays[j]),inner(rays[j],rays[k])),inner(rays[k],rays[i]))==(-1,0))
               for i,j,k in combinations(range(9),3))
    return [[[mul(x,conj(y)) for y in r] for x in r] for r in rays]

def sum_pairs(xs):
    a=(0,0)
    for x in xs:a=add(a,x)
    return a

@lru_cache(None)
def pencil():
    M=hesse()
    A=differences(M[0],M[3]); B=differences(M[1],M[3]);K=adj(B)
    # The characteristic polynomial of B is y(y²−3).
    assert sum(B[i][i][0] for i in range(3))==0 and det(B)==(0,0)
    assert sum(K[i][i][0] for i in range(3))==-3
    return A,B,K

def minor_values(y,mu,target):
    A,B,K=pencil()
    M=[[sub(add(times(add(K[i][j],times(B[i][j],y)),mu),
                 ((target-2-y+mu*y*y)*int(i==j),0)),A[i][j]) for j in range(3)] for i in range(3)]
    minors=[]
    for n in (1,2,3):
        val=det([row[:n] for row in M[:n]])
        assert val[1]==0
        minors.append(val[0])
    return minors

@lru_cache(None)
def inverse_bernstein(n):
    matrix=[]
    for i in range(n+1):
        x=Q(i,n)
        matrix.append([comb(n,j)*x**j*(1-x)**(n-j) for j in range(n+1)]+[int(i==j) for j in range(n+1)])
    for i in range(n+1):
        j=next(j for j in range(i,n+1) if matrix[j][i])
        matrix[i],matrix[j]=matrix[j],matrix[i]
        matrix[i]=[a/matrix[i][i] for a in matrix[i]]
        for j in range(n+1):
            if i!=j:
                matrix[j]=[a-matrix[j][i]*b for a,b in zip(matrix[j],matrix[i])]
    return [row[n+1:] for row in matrix]

def valid(left,right,mu,target):
    n=6
    rows=[minor_values(left+(right-left)*Q(i,n),mu,target) for i in range(n+1)]
    return all(sum(a*b for a,b in zip(row,v))>0 for row in inverse_bernstein(n) for v in zip(*rows))

def verify(data):
    target=Q(data["target"])
    assert 4<target<6
    start=Q(0)
    for right,mu in data["leaves"]:
        right,mu=Q(right),Q(mu)
        assert right>start and mu>=0 and valid(start,right,mu,target)
        start=right
    assert start**2>=3
    return len(data["leaves"]),target/2

if __name__=="__main__":
    print(verify(json.loads(Path(__file__).with_name("hesse_triple.json").read_text())))
