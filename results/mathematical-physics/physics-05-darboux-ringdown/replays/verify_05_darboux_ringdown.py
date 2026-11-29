import sympy as S
x=S.symbols('x',real=True)
w,En,E0=S.symbols('w E E0')
M=S.Matrix([[w,1],[w*w+E0-En,w]])
assert S.expand(M.det())==En-E0
W=-S.tanh(x)/3
e0=-S.Rational(1,9)
V0=S.simplify(W*W-S.diff(W,x)+e0)
V1=S.simplify(W*W+S.diff(W,x)+e0)
assert S.simplify(V0-S.Rational(2,9)/S.cosh(x)**2)==0
assert S.simplify(V1+S.Rational(4,9)/S.cosh(x)**2)==0
psi=S.cosh(x)**S.Rational(2,3)
phi=S.diff(psi,x)+W*psi
E=-S.Rational(4,9)
assert S.simplify(phi/psi-S.tanh(x)/3)==0
for f,V in [(psi,V0),(phi,V1)]:
    assert S.simplify(-S.diff(f,x,2)+V*f-E*f)==0
assert S.simplify(S.diff(phi/psi,x)-1/(3*S.cosh(x)**2))==0
# Exact Gamma zero mechanism using 1/Gamma(b)=b/Gamma(b+1).
b=S.symbols('b')
assert S.limit((b/S.gamma(b+1))/b,b,0)==1
for a in [S.Rational(-1,3), S.Rational(1,3), S.Rational(-2,3)]:
    assert a.is_integer is False
omega,nu=S.symbols('omega nu')
G=lambda r:(w-S.I*r)/(w+S.I*r)
assert S.factor((G(omega)-G(nu))*(w+S.I*omega)*(w+S.I*nu))==2*S.I*w*(nu-omega)
assert S.cancel((w-S.I*omega)/(-w+S.I*omega))==-1
print("Exact factorization, damped modes, simple Gamma zero, and exterior gain invariants PASS.")
