"""Extra tests independent of the interpolation frames. No numerical packages."""
import json, random
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from math import isqrt,prod
import verify

if not __debug__: raise RuntimeError("Enable assertions")
data=json.loads(Path(__file__).with_name('certificate.json').read_text())
p=2147483647
idx=range(9)
rng=random.Random(926108)
def unit():
    a,b,c=(rng.randint(1,500) for _ in range(3))
    v=pow(a*a+b*b+c*c,-1,p)
    return tuple(x*v%p for x in (2*a*c,2*b*c,a*a+b*b-c*c))
def dot(v,w):
    return sum(a*b for a,b in zip(v,w))%p
def mm(A,B):
    return [[dot(v,w) for w in zip(*B)] for v in A]
def tr(A):
    return sum(A[i][i] for i in idx)%p
def lin(a,b,c=1):
    return [(x+c*y)%p for x,y in zip(a,b)]
def test(V,blocks,coeff,near):
    G=[[dot(v,w) for w in V] for v in V]
    E=[[int(j==i) for j in idx] for i in idx]
    assert all(G[i][i]==1 for i in idx)
    B=[lin(g,e,-3) for g,e in zip(G,E)]
    M=mm(B,G)
    N=mm(B,M)
    d=tr(M)
    tau=(tr(N)-3*d)%p
    H=sum(x*x*(1-x*x) for row in G for x in row)%p
    target=[0,30,27,9,0,0]
    target=[z*1000*pow(64,-1,p)%p for z in target]
    target[0]-=(d+H if near else 1)*pow(10000,-1,p)
    nodes=[3,11,19,27] if near else [4,14,30]
    for e in product((-1,1),repeat=9):
        x=sum(e[i]*e[j]*G[i][j] for i in idx for j in idx)%p
        for a in nodes:
            r,s={3:(1,1),11:(2,1),19:(3,1),27:(1,3),4:(0,2),14:(4,1),30:(5,1)}[a]
            f=prod((x-b)*pow(a-b,-1,p) for b in nodes if b!=a)%p
            h=sum(pow(a-b,-1,p) for b in nodes if b!=a)
            target[r]-=1000*s*f*f*(1+(x-a)*(pow(2*a,-1,p)-2*h))*pow(512,-1,p)
    tensor={}
    for i,j in product(idx,repeat=2):
        T=lambda u,v:[G[u][k]**2*G[v][k]%p for k in idx]
        tensor[i,j]=dict(g=G[i][j],d=d,t=M[i][i],u=M[j][j],m=M[i][j],
              e=tau,w=N[i][i],z=N[j][j],n=N[i][j],
              I=E[i],J=E[j],L=B[i],R=B[j],W=mm([B[i]],B)[0],Z=mm([B[j]],B)[0],
              D=T(i,i),E=T(i,j),F=T(j,j),H=T(j,i))
    # Work in the span of the nine columns with scalar product G.
    # A cross product is represented by its three exterior coordinates.
    def word(t,name):
        a=prod(t[k] for k in name if k.islower())%p
        v=[t[k] for k in name if k.isupper()]
        if not v:return [a]
        x=[dot(v[0],w) for w in zip(*V)]
        if len(v)==1:return [a*y%p for y in x]
        y=[dot(v[1],w) for w in zip(*V)]
        return [a*(x[r]*y[s]-x[s]*y[r])%p for r,s in [(0,1),(0,2),(1,2)]]
    offset=0
    cache={}
    for b in blocks:
        factor={'1':1,'low':d-4,'high':(4 if near else 11)-d}[b['mult']]
        A=[]
        for row in b['rows']:
            parts=[]
            for coef,name in row:
                if name not in cache:
                    cache[name]={ij:word(t,name) for ij,t in tensor.items()}
                h=cache[name]
                parts.append([coef*x for i,j in tensor for x in lin(h[i,j],h[j,i],b['sym'])])
            v=[sum(z)%p for z in zip(*parts)]
            A.append(v)
            for k,u in enumerate(A):
                fac=(1 if k==len(A)-1 else 2)*factor*dot(u,v)%p
                target=lin(target,coeff[offset],-fac)
                offset+=1
    assert offset==len(coeff) and not any(z%p for z in target)

def residue(c):
    return c.numerator*pow(c.denominator,-1,p)%p
def positive(independent):
    # Direct Schur complements on symmetric rational approximations.
    A=[]
    scale=10**36
    for i,row in enumerate(independent):
        vals=[]
        for j,c in enumerate(row):
            a=sum(Q(isqrt(k*scale**2),scale)*q for k,q in zip((1,3,11,19,14,30),c))
            err=sum(map(abs,c))/scale
            assert err<Q(1,10**24)
            y=Q(round(a*10**21),10**21)
            if j<i:A[j].append(y)
            else:y-=Q(len(independent),10**21)
            vals.append(y)
        A.append(vals)
    while A:
        assert A[0][0]>0
        A=[[r[j+1]-r[0]*x/A[0][0] for j,x in enumerate(A[0][1:])] for r in A[1:]]
frames=[[unit() for _ in idx] for i in range(10)]
frames+=[[frames[0][0]]*9,[(0,1,0)]*4+[(1,0,0)]*5]
for near in (True,False):
    case=data['near' if near else 'mid']
    coeff=verify.verify(case,data['frames'],near)
    num=0
    for b in case['blocks']:
        A=[]
        for i in range(1,len(b['rows'])+1):
            A.append(coeff[num:num+i]);num+=i
        positive(A)
    mod=[list(map(residue,c)) for c in coeff]
    for V in frames:test(V,case['blocks'],mod,near)
    print("Second positivity test passed. Identity checks on",len(frames),"additional frames modulo",p)
