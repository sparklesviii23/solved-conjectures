"""Independent finite-field contraction and kernel checks. This file is diagnostic."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as r
from fractions import Fraction as Q
from functools import lru_cache as cache
from itertools import permutations
from random import Random
p=65537
def mod(q):
    f=Q(q)
    return (f.numerator*pow(f.denominator,-1,p))%p
def dot(x,y):return sum(u*v for u,v in zip(x,y))%p
def sub(x,y,a):return [(u-a*v)%p for u,v in zip(x,y)]
def cross(a,b):return [(a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3])%p for j in range(3)]
rng=Random(8923)
# Top three rows of a rational orthogonal six-by-six matrix.
W=[[int(j==i) for j in range(6)] for i in range(3)]
for _ in range(6):
    g=[rng.randrange(11) for _ in range(6)]
    W=[sub(z,g,2*dot(g,z)*pow(dot(g,g),-1,p)) for z in W]
V=list(zip(*W))
assert all(dot(W[i],W[j])==(i==j) for i in range(3) for j in range(3))
G=[[dot(u,v) for v in V] for u in V]
D=[G[i][i] for i in range(6)]
assert len(set(D))==6
u=[2*d%p for d in D]
iv=[pow(d,-1,p) for d in D]
probe=(1,3,7)
cost=[sub(probe,v,dot(v,probe)*m) for v,m in zip(V,iv)]
assert all(dot(x,y)==0 for x,y in zip(cost,V))
assignments=[perm+(-1,) for perm in permutations(range(6))]
@cache(None)
def direct(k,e,m):
    i,j,x=m
    d=[int(i==b)+int(j==b)+sum(int(a==b)+int(c==b) for a,c in x) for b in range(6)]
    assert all(t%2==0 for t in d)
    ans=0
    for perm in assignments:
        a=cost[perm[0]] if k==0 else probe
        y=dot(a,a) if i<0 else dot(a,V[perm[i]])*dot(a,V[perm[j]])%p
        for b,c in x:y=y*G[perm[b]][perm[c]]%p
        for b in range(6):
            w=perm[b]
            y=y*pow(iv[w],d[b]//2,p)*pow(u[w],e[b],p)%p
        ans+=y
    return ans%p
def check_words():
    stats=[0,0,0]
    for j in range(240):
        k=j%3
        a=[rng.randrange(4) for _ in range(j%7+3)]
        edges=list(zip(a,a[1:]+a[:1]))
        if k!=2 and rng.randrange(3):i,h=edges.pop()
        else:i=h=-1
        e=rng.choice([r.four,r.zero,r.diag,(2,1,1,0,0,0)])
        m=r.term(i,h,edges)
        H=r.red(k,e,m)
        rhs=sum(mod(v)*direct(c,f,w) for (c,f,w),v in H.items())%p
        assert rhs==direct(k,e,m)
        stats[k]+=1
    print('PASS 720 permutations of a rational tight frame, cost / operator / trace words',stats)
def kernel():
    # The complete square has 4 x 4 summands. Four diagonal terms
    # are represented relative to 12 ordered choices of distinct neighbors.
    for l in range(7):
        # Independently generate Legendre coefficients using the recurrence.
        prev={};curr={0:1}
        for j in range(l):
            y={k+1:Q((2*j+1)*v,j+1) for k,v in curr.items()}
            for k,v in prev.items():y[k]=y.get(k,0)-Q(j*v,j+1)
            prev,curr=curr,y
        assert curr==dict(r.addition(l))
        G0=[(-3,4,0),(0,0,5),(0,3,-4),(4,0,3)]
        def v(i,j):return sum(w*(Q(dot(G0[i],G0[j]) if dot(G0[i],G0[j])<=25 else dot(G0[i],G0[j])-p,25)**k)
                              for k,w in curr.items())
        c=[Q(1,2),Q(1,3),Q(2,7),Q(-4,9)]
        full=sum(c[i]*c[j]*v(i,j) for i in range(4) for j in range(4))
        restored=sum(c[i]*c[j]*v(i,j)+c[i]*c[i]/3 for i,j in permutations(range(4),2))
        assert full==restored>=0
    print('PASS harmonic polynomials and diagonal restoration through degree six')
def normals():
    # Unit vectors since the expansion omits diagonal inner products.
    V=[tuple(mod(Q(x,3)) for x in v) for v in [(1,2,2),(-2,1,-2),(2,2,-1),(0,3,0)]]
    G=[[dot(u,v) for v in V] for u in V]
    assert all(G[i][i]==1 for i in range(4))
    for i,j in permutations(range(4),2):
        for a,b in permutations(range(4),2):
            left=dot(probe,cross(V[i],V[j]))*dot(probe,cross(V[a],V[b]))
            right=0
            for sign,(u,w,g) in r.identity((i,j),(a,b)):
                q=dot(probe,probe) if u<0 else dot(probe,V[u])*dot(probe,V[w])
                for s,t in g:q=q*G[s][t]%p
                right+=q*sign
            assert (left-right)%p==0
    print('PASS 144 direct outer products of normals')
if __name__=='__main__':normals();kernel();check_words()
