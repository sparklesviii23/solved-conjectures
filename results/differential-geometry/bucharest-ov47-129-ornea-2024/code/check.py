# Diagonal Hopf surface A=diag(l1,l2); logarithmic field r=(a z1, b z2), a=log l1, b=log l2.
# w = b log z1 - a log z2 is constant on orbits of exp(s r); A = exp(r) acts trivially on w;
# the lattice is 2*pi*i*(aZ+bZ); density needs Re(2*pi*i*a/b) != 0, i.e. a/b not real.
import sympy as sp, cmath
s,z1,z2=sp.symbols('s z1 z2'); a,b=sp.symbols('a b')
w=lambda p,q: b*sp.log(p)-a*sp.log(q)
print('w(flow)-w =',sp.simplify(sp.expand_log(w(sp.exp(a*s)*z1,sp.exp(b*s)*z2)-w(z1,z2),force=True)))
l1,l2=0.5*cmath.exp(0.3j),0.25
A_,B_=cmath.log(l1),cmath.log(l2)
print('sample lambda1,lambda2:',l1,l2,' a/b =',A_/B_,' Re(2 pi i a/b) =',(2j*cmath.pi*A_/B_).real)
