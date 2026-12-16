# Replay: python3 -I check.py (needs sympy)
# Mall bundle on the Hopf surface (C^2 - 0)/<z -> a z>, automorphy factor M(z) = [[mu1, z1^2],[0, mu2]], mu1 = mu2 a^2.
# A holomorphic connection d + Gamma exists iff  M Gamma = (A^* Gamma) M + dM  has a holomorphic solution.
# We truncate Gamma at total polynomial degree D and check that the linear system for the homogeneous parts
# of degree <= D-? is inconsistent already in degree 1 (where dM lives).
import sympy as sp, itertools
a=sp.Rational(1,2); mu2=sp.Integer(1); mu1=mu2*a**2
z1,z2=sp.symbols('z1 z2'); D=3
mons=[z1**i*z2**j for d in range(D+1) for i in range(d+1) for j in [d-i]]
unk=[]; G=[[None,None],[None,None]]   # G[r][c] = (coeff of dz1, coeff of dz2)
for r in range(2):
    for c in range(2):
        comps=[]
        for k in range(2):
            cs=sp.symbols(f'g{r}{c}{k}_0:{len(mons)}'); unk+=cs
            comps.append(sum(ci*m for ci,m in zip(cs,mons)))
        G[r][c]=comps
M=sp.Matrix([[mu1,z1**2],[0,mu2]])
dM=[M.diff(z1),M.diff(z2)]            # dM = dM/dz1 dz1 + dM/dz2 dz2
eqs=[]
for k in range(2):                     # coefficient of dz_k
    Gk=sp.Matrix(2,2,lambda r,c:G[r][c][k])
    GkA=Gk.subs({z1:a*z1,z2:a*z2},simultaneous=True)*a   # (A^*Gamma) component: Gamma_k(a z) * a
    E=M*Gk-GkA*M-dM[k]
    for e in E:
        p=sp.Poly(sp.expand(e),z1,z2)
        for mon,coef in p.terms():
            if sum(mon)<=D-2:          # degrees not affected by truncation (f has degree 2)
                eqs.append(coef)
sol=sp.linsolve(eqs,unk)
print('truncation degree',D,'equations',len(eqs),'solutions:', 'NONE (inconsistent)' if sol==sp.EmptySet else 'exists')
# Control: non-resonant mu1 = 1/3 (no k with mu1 = mu2 a^{k+1}); the same system is then solvable.
