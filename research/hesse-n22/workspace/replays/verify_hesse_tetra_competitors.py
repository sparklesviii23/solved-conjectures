"""Independent SymPy coordinate replay; exact rational and quadratic-field checks."""
from sympy import I, Matrix, Rational as Q, eye, sqrt, expand, kronecker_product, zeros
from certify_hesse_double_tetra_user import SEED1_K_NUM,SEED2_K_NUM,SEED1_LABELS,SEED2_LABELS

A=eye(2)
sigmas=[Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),Matrix([[1,0],[0,-1]])]
signs=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
P=[(A+sum((sg*s for sg,s in zip(d,sigmas)),zeros(2))/sqrt(3))/2 for d in signs]
def cayley(K):
    U=((eye(4)-K)*(eye(4)+K).inv()).applyfunc(expand)
    assert (U.adjoint()*U).applyfunc(expand)==eye(4)
    return U
def user_K(entries):
    return Matrix([[k[0]+I*k[1] for k in row] for row in entries])/100
def exact(KR,KI):
    return (Matrix(KR)+I*Matrix(KI))/100
def sg(x):
    x=expand(x); r=x.coeff(sqrt(3)); q=expand(x-r*sqrt(3))
    assert q.is_Rational and r.is_Rational
    if not q: return int(r>0) if r>=0 else -1
    if not r: return int(q>0) if q>=0 else -1
    if q*r>0: return 1 if q>0 else -1
    diff=q*q-3*r*r
    assert diff!=0
    return (1 if q>0 else -1)*(1 if diff>0 else -1)
def ratio(x,y):
    x,y=expand(x),expand(y)
    return expand(x*(y.xreplace({sqrt(3):-sqrt(3)}))/expand(y*y.xreplace({sqrt(3):-sqrt(3)})))
def coords(K, labels, observables):
    U=cayley(K)
    return tuple(expand(sum((U[:,j].adjoint()*Qop[label]*U[:,j])[0] for j,label in enumerate(labels))) for Qop in observables)
v0=Q(3911649,5000000)
# Direct sum: test attached seeds using independently derived observables.
DSprojectors=[Matrix.diag(p,zeros(2)) for p in P]+[Matrix.diag(zeros(2),p) for p in P]
DSmargs=[Matrix.diag(A,zeros(2))]*4+[Matrix.diag(zeros(2),A)]*4
U1=coords(user_K(SEED1_K_NUM),SEED1_LABELS,(DSmargs,DSprojectors))
U2=coords(user_K(SEED2_K_NUM),SEED2_LABELS,(DSmargs,DSprojectors))
def mix(c1,c2,defect,v,lo,hi):
    d1,d2=defect(*c1),defect(*c2)
    assert sg(d1)*sg(d2)==-1
    f=ratio(d1,d1-d2)
    assert sg(f)==sg(1-f)==1
    ck=tuple(expand((1-f)*a+f*b) for a,b in zip(c1,c2))
    assert expand(defect(*ck))==0
    vk=expand(v(ck[0]))
    assert sg(vk-v0)==1 and sg(vk-lo)==sg(hi-vk)==1
    return vk
vcross=mix(U1,U2,lambda s,t:2*t-3*s+4,lambda s:(s-2)/2,Q(7855227694,10**10),Q(7855227696,10**10))
w=expand(1-ratio(v0,vcross))
assert sg(w/8-Q(508,10**6))==1
print("Direct sum: exact cross visibility",vcross.evalf(13),"certified depolarized perturbation radius", (w/8).evalf(13))

# New candidate, product tetrahedral SIC: exact two-seed certificate.
L=[kronecker_product(a,A)+kronecker_product(A,b) for a in P for b in P]
T=[kronecker_product(a,b) for a in P for b in P]
C1=coords(exact([[0,-9,-9,0],[9,0,0,-9],[9,0,0,-9],[0,9,9,0]],
                 [[-44,-21,-21,0],[-21,-2,0,-21],[-21,0,-2,-21],[0,-21,-21,39]]),
          [0,1,4,5],(L,T))
C2=coords(exact([[0,-7,-7,-11],[7,0,0,19],[7,0,0,19],[11,-19,-19,0]],
                 [[-29,-14,-14,-8],[-14,1,-13,-6],[-14,-13,1,-6],[-8,-6,-6,27]]),
          [0,1,4,10],(L,T))
vprod=mix(C1,C2,lambda l,t:3*l-4*t-8,lambda l:(l-4)/4,Q(789,1000),Q(790,1000))
print("Product: exact two-seed crossing at visibility",vprod.evalf(13))
for c in (C1,C2): print("Product seed (L,T)",[x.evalf(13) for x in c])
