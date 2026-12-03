"""Independent verification of the class-group matrix and local rank certificates."""
import itertools
import json
from math import isqrt
from pathlib import Path
from fractions import Fraction

base=Path(__file__).parent
cert=json.loads((base/'rank-cert.json').read_text())
loc=json.loads((base/'rank-local.json').read_text())

def factors(n):
    result={}
    p=2
    while p*p<=n:
        while n%p==0:
            result[p]=result.get(p,0)+1
            n//=p
        p+=1
    if n>1:result[n]=1
    return result


def det(a):
    m=[list(map(Fraction,row)) for row in a]
    out=1
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if m[k][i]),None)
        if k is None:return 0
        if i!=k:m[k],m[i]=m[i],m[k];out=-out
        pivot=m[i][i]
        out*=pivot
        for j in range(i+1,len(a)):
            ratio=m[j][i]/pivot
            for k in range(i+1,len(a)):m[j][k]-=ratio*m[i][k]
    return out


def absnorm(a,b):
    # A block multiplication matrix in 1,α,...,α⁴,ζ,...,ζα⁴.
    def mat(v,i,j):return v[(i-j)%5]*(2 if i<j else 1)
    return abs(det([[mat((a if i//5==j//5==0 else
                          [-t for t in b] if i<5 else b if j<5 else
                          [v-w for v,w in zip(a,b)]),i%5,j%5)
                     for j in range(10)] for i in range(10)]))


def eval_ff(poly,r,p,d):
    x,y=0,0
    for a in reversed(poly):
        x,y=(x*r[0]+d*y*r[1]+a)%p,(x*r[1]+y*r[0])%p
    return x,y


B=cert['basis']
# Check that the submitted list has one orientation per split prime of K of
# norm <=950. For degree two, nonrational conjugate roots are paired.
expected={}
for p in range(7,951):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    linears=sum(pow(t,5,p)==2 for t in range(p))
    linear_count=linears if p%3==1 else 0
    d=next(k for k in range(2,p) if pow(k,(p-1)//2,p)==p-1)
    quadratic_count=0
    if p*p<=950:
        quadratic_count=sum(eval_ff([-2,0,0,0,0,1],(k,l),p,d)==(0,0)
                            for k in range(p) for l in range(1,p))//2
    if linear_count+quadratic_count:expected[p]=linear_count+quadratic_count
assert len(B)==sum(expected.values())==79
seen=set()
for p,d,r,z in B:
    assert pow(d,(p-1)//2,p)==p-1
    assert eval_ff([-2,0,0,0,0,1],r,p,d)==(0,0) and eval_ff([1,1,1],z,p,d)==(0,0)
    assert not (r[1]==0 and z[1]!=0) and (not r[1] or p*p<=950)
    key=(p,d,r[0],min(r[1],(-r[1])%p))
    assert key not in seen
    seen.add(key)
for p,n in expected.items():assert sum(entry[0]==p for entry in B)==n

matrix=[]
for test in cert['relations']:
    a,b,n=test['a'],test['b'],test['n']
    assert absnorm(a,b)==n
    row=[0]*len(B)
    for p,v in factors(n).items():
        if p in (2,3,5):continue
        assert p**v<=950
        hits=[]
        for i,(q,d,r,z) in enumerate(B):
            if q!=p:continue
            aa=eval_ff(a,r,p,d)
            bb=eval_ff(b,r,p,d)
            for sign,(x,y) in [(1,z),(-1,(-1-z[0],-z[1]))]:
                if (aa[0]+bb[0]*x+d*bb[1]*y)%p==0 and (aa[1]+bb[0]*y+bb[1]*x)%p==0:
                    hits.append((i,sign,1+int(r[1]!=0)))
        total=sum(h[2] for h in hits)
        assert total<=v and all(total+deg>v for _,_,deg in hits)
        for i,sgn,_ in hits:row[i]=(row[i]+sgn)%3
    assert [[i,v] for i,v in enumerate(row) if v]==sorted(test['row'])
    matrix.append(row)
for j in range(79):
    k=next(i for i in range(j,79) if matrix[i][j])
    matrix[k],matrix[j]=matrix[j],matrix[k]
    for i in range(j+1,79):
        mult=matrix[i][j]*matrix[j][j]%3
        matrix[i]=[(v-mult*w)%3 for v,w in zip(matrix[i],matrix[j])]
print('79 verified principal-ideal rows have rank 79 modulo 3.')

# Independent coefficient basis: ζ²=−ζ−1 (not π²=−3π−3).
one=(1,0,0,0,0,0,0,0)
z=(0,0,0,0,1,0,0,0)
w=(0,1,0,0,0,0,0,0)
def plus(*vs):return tuple(sum(t)%9 for t in zip(*vs))
def sc(k,v):return tuple(k*t%9 for t in v)
def prod(a,b):
    raw=[[0]*5 for _ in range(3)]
    for i,v in enumerate(a):
        for j,t in enumerate(b):raw[i//4+j//4][(i%4+j%4)%5]+=v*t
    out=[]
    for k in (0,1):
        c=[v-t for v,t in zip(raw[k],raw[2])]
        out.extend((v-c[4])%9 for v in c[:4])
    return tuple(out)
def pw(a,n):
    if n==0:return one
    t=pw(a,n//2);t=prod(t,t)
    return prod(t,a) if n%2 else t
def ev(poly,a):
    v=sc(0,one)
    for c in reversed(poly):v=plus(prod(v,a),sc(c,one))
    return v

pi=plus(z,sc(-1,one))
alpha=sc(5,w)
cube_identity=set()
for cs in itertools.product(range(3),repeat=4):
    cube_identity.add(pw(plus(one,prod(pi,ev(cs,w))),3))
assert len(cube_identity)==27
G=[]
for a,b,l,_ in loc['global_generators']:
    assert absnorm(a,b)==1 and (a[0]%2,b[0]%2)==[(1,0),(0,1),(1,1)][l]
    G.append(pw(prod(plus(ev(a,alpha),prod(z,ev(b,alpha))),pw(z,(-l)%3)),80))

eta=plus(w,pw(w,4))
def x_for(b,n):
    target=plus(pw(b,3),sc(-2,one))
    x=pw(target,n)
    assert pw(x,5)==target
    return x
V=[]
for deg,*args in loc['local_basis']:
    if deg==1:
        s,t=args
        v=plus(alpha,x_for(plus(sc(s,one),sc(t,pi)),11))
    else:
        s,t,k,l=args
        v=one
        for y in (eta,plus(sc(-1,one),sc(-1,eta))):
            b=plus(sc(s,one),sc(t,y),sc(k,pi),sc(l,prod(pi,y)))
            v=prod(v,plus(alpha,x_for(b,29)))
    V.append(pw(v,80))
def span(vectors):
    points=[one]
    for v in vectors:
        new=[prod(x,v) for x in points]
        points+=new+[prod(x,v) for x in new]
    return points
def dimension(vectors):
    n=sum(a in cube_identity for a in span(vectors))
    assert n in [3**i for i in range(len(vectors)+1)]
    return len(vectors)-[3**i for i in range(len(vectors)+1)].index(n)
assert dimension(G)==4 and dimension(V)==5 and dimension(G+V)==7
real=[pw(ev(poly,alpha),80) for poly in ((-1,1),(1,1,0,1))]
assert dimension(real)==2 and dimension(real+V)==5
print('Modulo cubes: global dimension 4, local dimension 5, joint span 7, intersection 2.')
for n,b,val in json.loads((base/'log-values.json').read_text()):
    # Independent truncation with numerator products, not the term recurrence.
    from math import factorial, prod as iprod
    s=sum(Fraction((-1)**(k+n+15*k)*iprod(b+3*i for i in range(k))*2**k,
                   3**k*factorial(k)*(n+15*k)) for k in range(20))
    def v2(t):return (t&-t).bit_length()-1
    assert v2(s.numerator)-v2(s.denominator)==val
print('Signed logarithm valuations verified at 20 terms.')
