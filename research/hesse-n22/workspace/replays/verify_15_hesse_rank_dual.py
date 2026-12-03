"""Exact PVM witness: v*(flagged Hesse) < 0.782331. Requires SymPy."""
import itertools as it
import json
from collections import Counter
from pathlib import Path
import sympy as s

q=s.Rational
I=s.I
rad=s.sqrt(3)
def sign(z):
    z=s.expand(z)
    a=z.xreplace({rad:0}); b=s.expand((z-a)/rad)
    assert a.is_Rational and b.is_Rational
    if a>=0 and b>=0: return 0 if a==b==0 else 1
    if a<=0 and b<=0: return -1
    diff=a*a-3*b*b
    assert diff!=0
    return (1 if a>0 else -1)*(1 if diff>0 else -1)

def norm(M): return M.applyfunc(s.expand_complex)
om=(-1+I*rad)/2
X=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
Z=s.diag(1,om,s.conjugate(om))
f=s.Matrix([0,1,-1])
P=[]
for z,x in it.product(range(3), repeat=2):
    v=norm(X**x*Z**z*f)
    P.append(norm(v*v.H/2))
Fourier=s.Matrix(3,3,lambda j,k:om**(j*k))
Phase=s.diag(1,1,om)
gen=[]
for U,k in [(X,1),(Z,1),(Fourier,3),(Phase,1)]:
    assert norm(U.H*U)==k*s.eye(3)
    g=tuple(P.index(norm(U*Pj*U.H/k)) for Pj in P)+(9,)
    assert len(set(g))==10
    gen.append(g)
perms={tuple(range(10))}
todo=list(perms)
while todo:
    x=todo.pop()
    for g in gen:
        y=tuple(g[j] for j in x)
        if y not in perms:
            perms.add(y);todo.append(y)
assert len(perms)==216
counts=Counter()
for ix in it.combinations_with_replacement(range(10),4):
    counts[min(tuple(sorted(p[i] for i in ix)) for p in perms)]+=1
assert sum(counts.values())==715 and len(counts)==15

a,b=q(68,100),q(19631,100000)
W=[s.diag(Pj-a*s.eye(3),-b) for Pj in P]+[s.zeros(4)]
data=json.loads(Path(__file__).with_name('15_hesse_rank_dual_seeds.json').read_text())
v=q(782331,1000000)
target=(3+9*v)/4-a*(9+3*v)/4-b*3*(1-v)/4
maxbound=None
for ix,_,nums in data:
    assert tuple(ix) in counts
    del counts[tuple(ix)]
    sc,c0,c1,u,vv,w,p,j,k,f,*tt=[q(t-(99 if i in (0,1,2,9) else 0),10**7) for i,t in enumerate(nums)]
    Y=s.Matrix([[sc,u+I*vv,w+I*p,0],[u-I*vv,c0,j+I*k,0],
                [w-I*p,j-I*k,c1,0],[0,0,0,f]])
    m=Counter(ix)
    assert len(tt)==len(m)-1
    tr=Y.trace()
    for (label,r),t in zip(m.items(),tt+[0]):
        A=Y+t*s.eye(4)-W[label]
        assert sign(A[3,3])>0
        for sub in [(0,),(0,1),(0,1,2)]: # Sylvester's criterion
            D=A.extract(sub,sub)
            assert norm(D)==norm(D.H)
            assert sign(s.expand_complex(D.det()))>0
        tr+=r*t
    assert tr<target
    maxbound=tr if maxbound is None else max(maxbound,tr)
assert not counts
print('15 orbits, all 715 rank-patterns, certified PVM support <=',maxbound)
print('Noisy flagged Hesse at 0.782331 has larger exact witness score:',target)

intercept=(3-9*a-3*b)/4
slope=(9-3*a+3*b)/4
v_upper=(maxbound-intercept)/slope
assert v_upper<v
print("Certified upper bound =",v_upper,"=",v_upper.evalf(15))
