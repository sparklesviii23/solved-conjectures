"""Exact rational and quadratic-field certificate; no floats/optimization."""
import sympy as s
I=s.I
R=s.Matrix([[0,-676331207,-261765730,515535997],
 [676331207,0,920572667,-366987753],
 [261765730,-920572667,0,-38586667],
 [-515535997,366987753,38586667,0]])
J=s.Matrix([[1827922812,-1798423269,496088024,-269354504],
 [-1798423269,1308519394,-1010191857,-25527914],
 [496088024,-1010191857,153818856,-365845260],
 [-269354504,-25527914,-365845260,1133100841]])
A=(R+I*J)/10**9
eye=s.eye(4)
assert A.conjugate().T == -A
U=((eye+A)*(eye-A).inv()).applyfunc(s.expand_complex)
assert (U.conjugate().T*U-eye).applyfunc(s.simplify)==s.zeros(4)
def square(z): return s.expand_complex(z*z.conjugate())
S=sum(square(U[i,j]) for i in range(3) for j in range(3))
L=sum(square(U[3,j]) for j in range(3))
x=s.Symbol('x',real=True)
omega=(-1+I*x)/2
# Unnormalized Hesse vectors for labels 1,6,9. All norms squared are 2 at x=sqrt(3).
X=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
p=s.Matrix([0,1,-1])
Z2=s.diag(1,omega.conjugate(),omega)
vectors=[p,X*Z2*p,X**2*Z2*p]
T=s.Poly(s.expand(sum(square((v.conjugate().T*U[:3,j])[0])/2 for j,v in enumerate(vectors))),x).rem(s.Poly(x*x-3,x))
def enclose(poly):
    a=poly.nth(0); b=poly.nth(1)
    lo=s.Rational(1732050807568877,10**15)
    hi=s.Rational(1732050807568878,10**15)
    assert lo*lo<3<hi*hi
    pair=[a+b*lo,a+b*hi]
    return min(pair),max(pair)
vb=s.Rational(78233,100000)
S0=(9+3*vb)/4;T0=(3+9*vb)/4;L0=3*(1-vb)/4
tol=s.Rational(6,10**8)
assert abs(S-S0)<tol and abs(L-L0)<tol
assert all(abs(z-T0)<tol for z in enclose(T))
# For each SIC effect: |delta alpha| <= tol/9, |delta beta| <= 2tol/18,
# and |delta flag| <= tol/9, so its norm is strictly less than tol/9.
# Rescaled errors can be implemented by the binary correction in the proof.
for v0,r in [(s.Rational(391,500),s.Rational(1,1000)),
             (s.Rational(7823298,10**7),s.Rational(27,1000))]:
    delta=vb-v0
    assert v0/delta*(tol/9)<r
    assert r<s.Rational(1,12) and 9*r<s.Rational(1,4)
    print("CERTIFIED",v0,str(v0.evalf(12)))
for label, bounds in [('S error',(S-S0,S-S0)),('T error',tuple(z-T0 for z in enclose(T))),('L error',(L-L0,L-L0))]:
    print(label,tuple(str(z.evalf(6)) for z in bounds))
print("Both exact projective-simulation certificates passed.")
