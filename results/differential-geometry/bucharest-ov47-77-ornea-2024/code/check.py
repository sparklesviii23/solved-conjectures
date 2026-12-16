# Replay: python3 -I check.py (needs sympy) -- A = J3(3/2) + J1(7/3) on C^4: commuting B_j, A-invariance, Jacobi identity, generic rank 4.
import sympy as sp, itertools
z=sp.symbols('z1:5'); lam,mu=sp.Rational(3,2),sp.Rational(7,3)
J3=sp.Matrix([[lam,1,0],[0,lam,1],[0,0,lam]])
A=sp.diag(J3,mu)
N=J3-lam*sp.eye(3)
B=[sp.diag(sp.eye(3),0), sp.diag(N,0), sp.diag(N*N,0), sp.diag(sp.zeros(3),1)]
assert all((Bi*Bj-Bj*Bi)==sp.zeros(4) for Bi in B for Bj in B) and all(Bi*A==A*Bi for Bi in B)
Z=sp.Matrix(z); X=[Bi*Z for Bi in B]
def bracket(Xa,Xb): return sp.simplify(Xb.jacobian(z)*Xa - Xa.jacobian(z)*Xb)
assert all(bracket(X[i],X[j])==sp.zeros(4,1) for i in range(4) for j in range(4))
# bivector matrix P_ij = X1_i X2_j - X2_i X1_j + X3_i X4_j - X4_i X3_j
P=sp.zeros(4)
for a,b in [(0,1),(2,3)]:
    P+=X[a]*X[b].T-X[b]*X[a].T
# Poisson: Jacobi identity for coordinate brackets {z_i,z_j}=P_ij
ok=True
for i,j,k in itertools.combinations(range(4),3):
    e=sum(P[i,l]*sp.diff(P[j,k],z[l])+P[j,l]*sp.diff(P[k,i],z[l])+P[k,l]*sp.diff(P[i,j],z[l]) for l in range(4))
    ok&= sp.expand(e)==0
# invariance: P(Az) == A P(z) A^T
Az=A*Z; Psub=P.subs(dict(zip(z,Az)),simultaneous=True)
inv=sp.expand(Psub-A*P*A.T)==sp.zeros(4)
r=P.subs({z[0]:1,z[1]:2,z[2]:3,z[3]:5}).rank()
print('Jacobi',ok,'invariant',inv,'rank at generic point',r)
