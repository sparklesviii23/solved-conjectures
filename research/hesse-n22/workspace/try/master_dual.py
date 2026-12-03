"""Exact checks for the corrected dual, greedy threshold, and plane compression."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

# Eisenstein integer coordinates p+q omega, omega^2=-1-omega.
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d,a*d+b*c-b*d)
def conj(x): return (x[0]-x[1],-x[1])
def norm(x): return mul(x,conj(x))[0]
def dot(x,y):
    out=(0,0)
    for a,b in zip(x,y):out=add(out,mul(conj(a),b))
    return out

def verify():
    if not __debug__:raise RuntimeError("Run without -O")
    for d in (3,4):
        # Identical PSD identities and identical singular rank-one projectors.
        for v in (Q(3,4),Q(4,5)):
            for rank in (1,d):
                assert d*((1-v)*rank/d)-rank==-v*rank<0
        # Haar maximum on the probability simplex by inclusion-exclusion.
        mean=sum(Q((-1)**(k+1)*comb(d,k),d*k) for k in range(1,d+1))
        assert mean==sum(Q(1,k*d) for k in range(1,d+1))
        assert (d*mean-1)/(d-1)=={3:Q(5,12),4:Q(13,36)}[d]
    rays=[]
    for shift in range(3):
        for phase in [(1,0),(0,1),(-1,-1)]:
            h=[(0,0),(1,0),(-phase[0],-phase[1])]
            rays.append(h[shift:]+h[:shift])
    assert all(dot(x,x)==(2,0) for x in rays)
    assert all(norm(dot(x,y))==1 for x,y in combinations(rays,2))
    for a in range(9):
        pairs=set()
        for b,c in combinations([j for j in range(9) if j!=a],2):
            x=dot(rays[b],rays[c]);y=mul(dot(rays[b],rays[a]),dot(rays[a],rays[c]))
            # <b|(I-P_a)|c> = (2x-y)/4
            pairs.add(norm((2*x[0]-y[0],2*x[1]-y[1])))
        assert pairs=={3,9}
    # Exact projected pair optimum gives v=(3+sqrt(6))/8.
    assert (8*Q(6811,10000)-3)**2 < 6 < (8*Q(6812,10000)-3)**2
    assert 3*Q(45,1000) < 2*(Q(3,4)-Q(6812,10000))
    # Weighted Jung proof for two-dimensional corrected costs.
    assert 1-Q(1,3)*3==0 and Q(8164,10000)**2<Q(2,3)
    w=Q(8164,10000)
    for d,v,delta in [(3,Q(7932,10000),Q(1,80)),(4,Q(7824,10000),Q(1,110))]:
        assert (1-v)/d<(1-w)/2
        assert w-v-(d-2)*(1+w)*delta>0
    # Exact algebraic threshold upper brackets inherited from the fixed milestones.
    def h(v):return ((((((1326634929*v-1571541750)*v+13239855)*v+342101772)*v-456705)*v-14959926)*v-384191)
    assert h(Q(7823,10000))*h(Q(7824,10000))<0
    def trine_root(v):
        x=(6*v-1)/4
        return 8*x**3-6*x-1
    assert trine_root(Q(7931,10000))<0<trine_root(Q(7932,10000))
    print("Corrected dual, greedy Hesse ceiling, oblivious ONB ceilings and plane-tail exclusion passed.")

def verify_recovery():
    # Readable constants are the fixed coefficient rows in the embedded gram.py.
    cases=[(3,Q(74377460209,112500000000),-40946496,70214677,9985,
            Q(6725207285627,10156235866817)),
           (4,Q(28555848226133,51200000000000),-32327674,54527537,9994,
            Q(1047986056562837,1878271621604627))]
    for d,w,a,b,scale,target in cases:
        h=Q(1,3)+Q(scale,10**12)*(a*(3-Q(3,d))+b*(1-Q(1,d*d)))
        assert h>0
        # f(c)=c³/(D-c) has second derivative 2c(3D²-3Dc+c²)/(D-c)³.
        D=d-1
        assert D>=2
        c=Q(1,d)
        K=(3*h/d**3)*d*d*c**3/(D-c)
        assert K==3*h/(d**3*(d*d-d-1))
        lam=1/(1+K)
        assert lam*w+1-lam==target>w
        print("Universal binary recovery, d =",d,"visibility",target)

if __name__=="__main__":
    verify()
    verify_recovery()
