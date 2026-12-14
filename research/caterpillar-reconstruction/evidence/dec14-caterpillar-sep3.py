"""Exact local checks for sep3.md. Requires sympy. No random testing."""
import sympy as s
from itertools import product
from fractions import Fraction as F

eta,L=s.symbols("eta L")
q=eta-1
X=s.diag(1,q,q**3)
K=s.ones(3)-s.eye(3)
A=K*X
B=s.trace(X)*s.eye(3)-X
def cut(p,n=5):
    p=s.expand(p)
    return sum(p.coeff(eta,k)*eta**k for k in range(n))
def at(M,n=5):return M.applyfunc(lambda p:cut(p,n))
chi=(L*s.eye(3)-A).det().expand()
assert chi.subs(eta,0)==s.expand((L-1)*(L**2+L+2))
lam=1
for j in range(1,6):
    lam-=s.expand(chi.subs(L,lam)).coeff(eta,j)*eta**j/4
assert cut(lam)==1-2*eta+3*eta**2/4+9*eta**4/64
chi1=(L*s.eye(3)-A*B).det().expand()
assert cut(chi1.coeff(L,1),2)==-8*eta
assert cut(chi1.coeff(L,0),3)==12*eta**2
p=s.Matrix([s.series((lam+q)/(lam+x),eta,0,5).removeO()
            for x in X.diagonal()])
assert p.subs(eta,0)==s.Matrix([0,1,-1])
r=at(p.T*X)
def coef(M,k):return M.applyfunc(lambda x:x.expand().coeff(eta,k))
P,Q=s.symbols("P Q")
rows=[]
for d,(value,proj,l) in enumerate([
        (-s.Rational(1,2),P-2*Q,2),
        (-5,10*P+4*Q,6),
        (-297,594*P+252*Q,None)]):
    assert cut(r[0],d+1)==0 and coef(r,d+1)[0]==value
    assert all(cut(x,d)==0 for x in r[1:])
    y=at(r*B)
    assert all(cut(x,d+1)==0 for x in y)
    z=(coef(y,d+1)*s.Matrix([P,Q,Q]))[0]
    assert z==proj
    a,b=s.fraction(s.cancel(-z.coeff(Q)/z.coeff(P)))
    norm=a*a-a*b+2*b*b
    assert norm==[4,64,2836][d]
    rows.append((value,proj,norm))
    if l:
        r=at(y*A**l)
        assert cut(r[0],d+2)==0
print("dark rows:",rows)

# Compare the two-coordinate recurrence with the physical inverse
# over the rationals at q=-1, including adjacent and separated words.
A0=A.subs(eta,0)
J=s.Matrix([[0,-2],[1,-1]])
E=[A0**(-k) for k in range(12)]
power=[J**(-k) for k in range(12)]
for k in range(2,12):
    Pk,Qk=(J**k)[:,0]
    assert Pk**2-Pk*Qk+2*Qk**2==2**k
    assert power[k][1,1]==Pk/2**k and 0<abs(power[k][1,1])<=s.Rational(1,2)
count=0
for t,k,l,a,b in product(range(2),range(4),range(1,12),[1,2,3,9,27],[1,2,12,36]):
    rho=s.Matrix([[0,1,-1] if t==0 else [1,2,-2]])
    y=rho*E[k]
    R=s.Integer(0) if t==0 else power[k][0,1]/4
    assert (y[1]+y[2])/(y[1]-y[2])==R
    for f,step in [(a,l),(b,0)]:
        w=3**(-s.Integer(f))*(1+R)/(1-R)
        y=y*s.diag(0,s.Rational(1,3**f),1)
        assert w==-y[1]/y[2] and 1 < w*3**(f+1) < 9
        R=(w-1)/(w+1)*power[step][1,1]
        y=y*E[step]
        assert (y[1]+y[2])/(y[1]-y[2])==R
    count+=1
print("inverse records:",count)
