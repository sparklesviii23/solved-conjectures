# Non-diagonal Hopf surface: A = [[lam,1],[0,lam]], A^t = lam^t [[1, t/lam],[0,1]].
# Check: u = z1/z2 - log(z2)/(lam*log(lam)) is invariant under A^t,
# and du/dz2 along {z1=c} equals -c/z2^2 - 1/(lam log(lam) z2).
import sympy as sp
z1,z2,t,lam,c=sp.symbols('z1 z2 t lam c')
L=sp.log(lam)
u=lambda a,b: a/b - sp.log(b)/(lam*L)
w1=lam**t*(z1+t*z2/lam); w2=lam**t*z2
diff=sp.simplify(sp.expand_log(u(w1,w2)-u(z1,z2),force=True))
print('u(A^t z)-u(z) =',diff)
print('du/dz2 on z1=c:',sp.simplify(sp.diff(u(c,z2),z2)))
# A^t is a group: A^1 = A
print('A^1 =',sp.Matrix([[lam,1],[0,lam]])==sp.Matrix([[lam*(1),lam*(1/lam)],[0,lam]]))
