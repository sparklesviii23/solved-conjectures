"""Independent finite-field spot tests of the exact marked contractions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as r
from fractions import Fraction as Q
from functools import lru_cache as cache
from itertools import permutations
import random

# Evaluate Gaussian rationals at i = 256 modulo 65537.
prime=65537
assert (256*256+1)%prime==0
def val(y):
    f=Q(y)
    return (f.numerator*pow(f.denominator,-1,prime))%prime
def pair(a,b):return sum(x*y for x,y in zip(a,b))%prime
def frame(im):
    # Three rows of squared norms 1,1,3/10, followed by two unitary reflections.
    W=[[0,0,0,1,0],[0,0,0,0,1],[val(Q(x,10)) for x in [5,2,1,0,0]]]
    for h in [[(3,2),(4,5),(-1,4),(1,0),(2,-3)],[(7,-1),(5,3),(4,0),(0,3),(-1,1)]]:
        m=[(a+im*b)%prime for a,b in h]
        n=[(a-im*b)%prime for a,b in h]
        scale=2*pow(pair(m,n),-1,prime)
        W=[[(y-scale*pair(row,m)*x)%prime for x,y in zip(n,row)] for row in W]
    return [(0,0,1)]+list(zip(*W))
V=frame(256);U=frame(-256)
G=[[pair(x,y) for y in V] for x in U]
length=[G[i][i] for i in r.nodes]
inv=[pow(z,-1,prime) for z in length]
weights=[val(Q(7,5))]+[2*z%prime for z in length[1:]]
assert all(sum(weights[k]*V[k][i]*U[k][j]*inv[k] for k in r.nodes)%prime==2*(i==j)
           for i in range(3) for j in range(3))
def probe(im):return [3+im,2+5*im,8-3*im]
def compress(x,y,i):
    g=pair(y[i],x)*inv[i]%prime
    z=U if y is V else V
    return [(a-b*g)%prime for a,b in zip(x,z[i])]
W=[compress(probe(256),U,i) for i in r.nodes]+[probe(256)]
T=[compress(probe(-256),V,i) for i in r.nodes]+[probe(-256)]
assert all(pair(T[i],V[i])==pair(U[i],W[i])==0 for i in r.nodes)
probe0={(q,a,b):(pair(T[q],W[q]) if a==-1 else pair(T[q],V[a])*pair(U[b],W[q])%prime)
        for q in range(7) for a,b in [(-1,-1)]+[(s,t) for s in r.nodes for t in r.nodes]}
@cache(None)
def fillings(t):
    return [p[:t]+(0,)+p[t:]+(-1,) for p in permutations(range(1,6))]
@cache(None)
def evaluate(k,t,e,m):
    a,b,x=m
    deg=[sum(i==q for i,j in x)+int(b==q) for q in r.nodes]
    result=0
    for p in fillings(t):
        j=p[0] if k==0 else 6
        y=probe0[j,p[a],p[b]]
        z=probe0[j,p[b],p[a]]
        for h,l in x:
            y=y*G[p[h]][p[l]]%prime
            z=z*G[p[l]][p[h]]%prime
        v=y+z
        for i in r.nodes:
            v=v*pow(weights[p[i]],e[i],prime)*pow(inv[p[i]],deg[i],prime)%prime
        result+=v
    return result%prime
def sample(rng,sz):
    # A balanced closed walk with a random edge replaced by an outer product.
    k=rng.randrange(3)
    v=[rng.randrange(4) for _ in range(sz)]
    p=[(v[i-1],v[i]) for i in range(len(v)) if v[i-1]!=v[i]]
    if k==2 or rng.randrange(3)==0:a=b=-1
    elif p:b,a=p.pop()
    else:a=b=v[0]
    return k,rng.choice([0,1,2,3,5]),rng.choice([r.four,r.empty,(1,0,1,0,0,0)]),r.word(a,b,p)
def run():
    rng=random.Random(9261)
    r.A=Q(7,5)
    for K in [Q(7,5),Q(34,25)]:
        r.K=K;r.reduce.cache_clear()
        stats=[0,0,0]
        for j in range(180):
            k,t,e,m=sample(rng,3+j%7)
            h=r.reduce(k,t,e,m)
            y=sum(evaluate(q,b,d,M)*val(v) for (q,b,d,M),v in h.items())%prime
            assert evaluate(k,t,e,m)==y,(k,t,e,m,y,h)
            stats[k]+=1
        print('PASS 120 permutations per word, K =',K,'cost / operator balance / trace balance',stats)
if __name__=='__main__':run()
