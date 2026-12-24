# For q >= n/2 the integrand (1+w)^m R^b w^(-k-1) decays like w^(n-2q-2) at infinity, so
# gamma_k = [w^k] (1+w)^m R^b = -(Res_{w=omega} + Res_{w=omega-bar}): the coefficient is carried by the cube-root poles.
import sympy as sp
from exact import gam
w=sp.symbols('w')
om=sp.Rational(-1,2)+sp.sqrt(3)*sp.I/2
for (n,q,k) in ((20,15,5),(24,19,7),(30,24,9),(16,8,4)):
    m=n-q; b=q+1-k
    f=(1+w)**m*((1+w)/(1+w+w**2))**b*w**(-k-1)
    r=sp.residue(f,w,om)+sp.residue(f,w,sp.conjugate(om))
    print((n,q,k),'gamma =',gam(m,b,k),' -(sum of residues at omega, omega-bar) =',sp.nsimplify(sp.simplify(-r)), ' (n-2q-2 = %d)'%(n-2*q-2))
