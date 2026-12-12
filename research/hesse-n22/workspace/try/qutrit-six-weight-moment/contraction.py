"""Check the two new defect transfers by direct evaluation on a rational frame."""
import sys
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations, product
from math import prod
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:raise RuntimeError('Assertions required')
I=[int(i==j) for i in range(3) for j in range(3)]
def trace(M):return M[0]+M[4]+M[8]
def inc(M,H,c):
    for j in range(9):M[j]+=c*H[j]
def mat():return [0]*9
def vals(axes,weights,base):
    # Two planar orthonormal pairs and a common normal. Add
    # copies of the normal when testing more than five slots.
    c,d=axes
    V=[[9,0,0],[0,9,0],[9*c,9*d,0],[-9*d,9*c,0]]+[[0,0,9]]*(len(weights)-4)
    u=list(map(F,weights))
    G=[[sum(x*y for x,y in zip(v,w)) for w in V] for v in V]
    assert sum(u)==9 and all(G[i][i]==81 for i in range(len(V)))
    assert all(sum(u[k]*v[i]*v[j] for k,v in enumerate(V))==3*81*(i==j)
               for i in range(3) for j in range(3))
    @lru_cache(None)
    def pair(i,j):
        return [F(V[i][r]*V[j][s]+V[j][r]*V[i][s],162)
                for r in range(3) for s in range(3)]
    def eval_m(ids,i,j,x):
        return (I if i<0 else pair(ids[i],ids[j])),F(
             prod(G[ids[h//4]][ids[h%4]] for h in x),81**len(x))
    return u,eval_m

def compare(data,axes,weights,base):
    u,M=vals(axes,weights,base)
    use=[t for t in data["transfer"] if t[0]]
    p=replay.Proof({**data,'transfer':use})
    p.transfers()
    J=mat();s={j:F(0) for j in base}
    for l in set(range(len(u)))-set(base):
        w=u[l]*prod(u[a] for a in base)*p.mult
        for perm in permutations(base):
            full=perm+(l,)
            for k,i,j,x,z,r in use:
                assert z==3
                H,f=M(full,i,j,x)
                if k==1:inc(J,H,f*w*r)
                else:
                    assert H==I and k==2
                    s[perm[0]]+=f*w*r
    T={i:mat() for i in base}
    for perm in permutations(base):
        for e,t in p.T.items():
            n=len(set(permutations(e)))
            w=prod(u[j]**a for j,a in zip(perm,e))*F(n,6)
            for i,words in enumerate(t):
                for (a,b,x),c in words.items():
                    H,f=M(perm,a,b,x)
                    inc(T[perm[i]],H,w*f*c)
    U=list(map(sum,zip(*T.values())))
    assert any(J) and any(s.values())
    for i in base:
        a=mat();b=mat()
        inc(a,I,(2*trace(U)-3*trace(T[i]))*F(1,9))
        inc(a,U,F(-1,3))
        inc(b,J,F(1,3))
        inc(b,I,(-trace(J)+s[i]-sum(s.values())*F(1,3))*F(1,9))
        assert a==b and any(a)
    print("checked",len(use),"defect transfers on",base,"four-slot sums agree with contraction")

c=replay.read(sys.argv[1])
n=c['contacts']
assert n==6
l,h=F(3,8),F(21,8)
a,b=(F(*p) for p in c['box'])
assert a<=(l*l+h*h)/3<=b
compare(c,(F(3,5),F(4,5)),[l,l,h,h,l,h],(0,2,4))
compare(c,(F(-12,13),F(5,13)),[h,h,l,l,h,l],(1,3,n-1))
print('PASS')
