"""Exact verifier for the nine-vector mean. Python 3.10+ standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import isqrt, prod
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
S = 15
BASE = 10**13
ROOTS = (1, 3, 11, 19, 14, 30)
REFERENCE = (0, 30, 27, 9, 0, 0)  # divide by 64
I = range(9)
J = range(3)

def parts(n, least=1):
    if n == 0:
        yield ()
    for k in range(least,n+1):
        for p in parts(n-k,k):
            yield (k,) + p

def dimension():
    counts = []
    for n in range(8):
        s = 0
        for partition in parts(n):
            h = Counter({0:1})
            for k, r in Counter(partition).items():
                f = Counter(sum(c) for c in combinations_with_replacement(range(-2*k,2*k+1),r))
                g = Counter()
                for a,x in h.items():
                    for b,y in f.items():
                        g[a+b] += x*y
                h = g
            s += h[0]-h[1]
        counts.append(s)
    assert counts == [1,0,1,1,3,3,11,13] and sum(counts) == 33
    print("Invariant dimensions", counts, "total",sum(counts))

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def cross(u,v):
    return tuple(u[k-2]*v[k-1]-u[k-1]*v[k-2] for k in J)

def mul(poly,a,b):
    return [a*x+b*y for x,y in zip(poly+[0],[0]+poly)]

def hermite(a,nodes):
    # Contribution at node a, divided by sqrt(a).
    p = [Q(1)]
    slope = Q(1,2)/a
    for b in nodes:
        if b != a:
            for _ in range(2):
                p = mul(p,-Q(b)/(a-b),Q(1)/(a-b))
            slope -= Q(2)/(a-b)
    return mul(p,1-a*slope,slope)

def bound_lower(x,precision=10**30):
    return sum(Q(c*(isqrt(r*precision**2)+(c<0)),precision) for c,r in zip(x,ROOTS))

def outer():
    # Cubic interpolant in Y = X-9
    a,b = Q(12,5), Q(51,10)
    x,y = a*a,b*b
    p = [a*s+b*t for s,t in zip(hermite(x,(x,y)),hermite(y,(x,y)))]
    c0,c1,c2,c3 = p
    alpha = c0+9*c1+81*c2+729*c3
    beta = c2+27*c3
    assert c3 > 0
    assert bound_lower(REFERENCE)/64 > Q(2824,1000)
    for d,u in ((11,Q(34,25)), (54,Q(3))):
        assert u*u >= Q(d,6)
        top = alpha+beta*(36+2*d)+c3*(144+48*d+8*d*u)
        assert top < Q(2824,1000)
        print("Outer endpoint", d, "upper bound",top)

def rhs(V,d,H,near):
    # All coefficients refer to the basis of radicals ROOTS.
    nodes = (3,11,19,27) if near else (4,14,30)
    mom = [0]*8
    for eps in product((-1,1),repeat=9):
        x = sum(dot(eps,c)**2 for c in zip(*V))
        power = 1
        for k in range(8):
            mom[k] += power
            power *= x
    moments = [Q(z,512*S**(2*k)) for k,z in enumerate(mom)]
    assert moments[0]==1 and moments[1]==9
    out = [Q(1000*c,64) for c in REFERENCE]
    for a in nodes:
        i,j = {3:(1,1),11:(2,1),19:(3,1),27:(1,3),
               4:(0,2),14:(4,1),30:(5,1)}[a]
        assert a==ROOTS[i]*j*j
        out[i] -= 1000*j*dot(moments,hermite(a,nodes))
    out[0] -= (Q(d,S**4)+Q(H,S**8) if near else Q(1))/10000
    return [c*S**14 for c in out]

# Degree and sign parity. Mask 1 refers to i and mask 2 to j.
meta = {'g':(2,3),'d':(4,0),'t':(4,0),'u':(4,0),'m':(4,3),
        'e':(6,0),'w':(6,0),'z':(6,0),'n':(6,3),
        'I':(1,1),'J':(1,2),'L':(3,1),'R':(3,2),'W':(5,1),'Z':(5,2),
        'D':(7,1),'E':(7,2),'F':(7,2),'H':(7,1)}

def validate(block,near):
    assert block['kind'] in (0,1,2) and block['sym'] in (-1,0,1)
    assert not block['sym'] or block['parity'] in (0,3)
    assert block['mult'] in (('1','high') if near else ('1','high','low'))
    degree = 7 if block['mult']=='1' else 5
    for row in block['rows']:
        for c,name in row:
            assert type(c) is int
            mask=0
            for k in name:
                mask ^= meta[k][1]
            assert mask == block['parity']
            assert sum(meta[k][0] for k in name) <= degree
            assert sum(k.isupper() for k in name)==block['kind']
    n = len(block['rows'])
    assert len(block['matrix'])==n*(n+1)//2
    assert all(type(m) is int for m in block['matrix'])

def tensors(V):
    assert len(V)==9 and all(len(x)==3 and dot(x,x)==S**2 for x in V)
    assert all(type(y) is int for x in V for y in x)
    g = [[dot(x,y) for y in V] for x in V]
    B = [[sum(x[i]*x[j] for x in V)-3*S*S*(i==j) for j in J] for i in J]
    mv = lambda x: tuple(dot(b,x) for b in B)
    d = sum(dot(b,b) for b in B)
    e = sum(dot(b,mv(b)) for b in B)
    H = sum(a*a*(S**4-a*a) for row in g for a in row)
    L = list(map(mv,V))
    W = list(map(mv,L))
    T = [[tuple(sum(g[i][k]**2*g[j][k]*V[k][r] for k in I)
                for r in J) for j in I] for i in I]
    out = {}
    for i,j in product(I,repeat=2):
        out[i,j] = dict(g=g[i][j],d=d,t=dot(V[i],L[i]),u=dot(V[j],L[j]),
            m=dot(V[i],L[j]),e=e,w=dot(L[i],L[i]),z=dot(L[j],L[j]),n=dot(L[i],L[j]),
            I=V[i],J=V[j],L=L[i],R=L[j],W=W[i],Z=W[j],
            D=T[i][i],E=T[i][j],F=T[j][j],H=T[j][i])
    return out,d,H

def evaluate(P,name,degree):
    a = S**(degree-sum(meta[c][0] for c in name))
    a *= prod(P[c] for c in name if c.islower())
    v = [P[c] for c in name if c.isupper()]
    z = (1,) if not v else v[0] if len(v)==1 else cross(*v)
    return tuple(a*b for b in z)

def columns(P,d,blocks,near):
    cache={}
    out=[]
    for block in blocks:
        sym = block['sym']
        mult = block['mult']
        factor = {'1':1,'high':(4 if near else 11)*S**4-d,'low':d-4*S**4}[mult]
        degree = 7 if mult=='1' else 5
        vectors=[]
        for row in block['rows']:
            pieces=[]
            for coef,name in row:
                k = name,degree,sym
                if k not in cache:
                    w = {ij:evaluate(t,name,degree) for ij,t in P.items()}
                    cache[k] = [a+sym*b for i,j in P for a,b in zip(w[i,j],w[j,i])]
                pieces.append([coef*x for x in cache[k]])
            v = list(map(sum,zip(*pieces)))
            for u in vectors:
                out.append(2*factor*dot(u,v))
            out.append(factor*dot(v,v))
            vectors.append(v)
    return out

def solve(A,B):
    # Nonsingular evaluation minor and all radical corrections, exactly.
    n = len(A)
    assert len(B)==n and all(len(row)==n for row in A)
    L = [list(map(Q,a))+b for a,b in zip(A,B)]
    for j in range(n):
        k = next(k for k in range(j,n) if L[k][j])
        L[k],L[j] = L[j],L[k]
        L[j] = [x/L[j][j] for x in L[j]]
        for k in range(n):
            if k!=j and L[k][j]:
                L[k] = [x-L[k][j]*y for x,y in zip(L[k],L[j])]
    return [row[n:] for row in L]

def positive(chunks):
    # Each entry of A is a lower approximation to 10^18 times an
    # algebraic entry. The final rounding error is strictly less than 2.
    n = len(chunks)
    scale = 10**18
    A = [[0]*n for _ in range(n)]
    for i,row in enumerate(chunks):
        for j,c in enumerate(row):
            assert sum(abs(x) for x in c)<10**10
            a = int((scale*bound_lower(c))//1)
            A[i][j] = A[j][i] = a
        A[i][i] -= 2*n
    prev = 1
    for k in range(n):
        p = A[k][k]
        assert p>0,('nonpositive leading minor', k,p)
        for i in range(k+1,n):
            for j in range(k+1,n):
                z = p*A[i][j]-A[i][k]*A[k][j]
                A[i][j],rem = divmod(z,prev)
                assert rem==0
        prev = p

def verify(data,frames,near):
    blocks = data['blocks']
    for block in blocks:
        validate(block,near)
    num = [v for b in blocks for v in b['matrix']]
    A=[]; Y=[]
    for V in frames:
        P,d,H = tensors(V)
        A.append(columns(P,d,blocks,near))
        Y.append(rhs(V,d,H,near))
    piv = data['pivots']
    assert len(piv)==len(set(piv))==33-int(near)
    assert all(0<=j<len(num) for j in piv)
    L = [[a[j] for j in piv] for a in A]
    B = [list(y) for y in Y]
    for a,b in zip(A,B):
        b[0] -= Q(dot(a,num),BASE)
    if near:
        assert all(x==0 for x in A[0]+Y[0])
    sol = solve(L[int(near):],B[int(near):])
    for a,b in zip(L,B):
        assert [dot(a,x) for x in zip(*sol)]==b
    coefs = [[Q(v,BASE)]+[Q(0)]*5 for v in num]
    for j,delta in zip(piv,sol):
        coefs[j] = [x+y for x,y in zip(coefs[j],delta)]
    k=0
    for block in blocks:
        mat=[]
        for i in range(1,len(block['rows'])+1):
            mat.append(coefs[k:k+i])
            k+=i
        positive(mat)
    assert k==len(num)
    print('Near' if near else 'Middle', 'rank',len(piv),'positive blocks',len(blocks),'entries',k)
    return coefs

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    assert len(data['frames'])==33
    dimension()
    outer()
    verify(data['near'],data['frames'],True)
    verify(data['mid'],data['frames'],False)
    print('Exact verification passed')
