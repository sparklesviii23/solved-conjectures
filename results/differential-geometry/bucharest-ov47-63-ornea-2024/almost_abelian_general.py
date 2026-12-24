# Replay: python3 -I almost_abelian_general.py
# Thm 4.4, general integrable almost abelian A = [[a,0],[v,B]] (B complex-linear, tr A = 0, no LCK condition):
# prints the eigenvalues of rho(., J.); expected: two equal negative values, rest 0.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L
rng=np.random.default_rng(5)
for n in (2,3,4):
  m=2*n; J=L.Jmat(m)
  for t in range(4):
    # h = span(e1..e_{m-1}) (0-based 1..), f1=e1, V=e2..; A=[[a,0],[v,B]], B complex-linear on V
    k=n-1; Bc=rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)); Bc-=np.trace(Bc).real/k*np.eye(k)*0
    B=np.zeros((2*k,2*k))
    for p in range(k):
      for q in range(k):
        z=Bc[p,q]; B[2*p:2*p+2,2*q:2*q+2]=[[z.real,-z.imag],[z.imag,z.real]]
    a=-np.trace(B); v=rng.normal(size=2*k)
    A=np.zeros((m-1,m-1)); A[0,0]=a; A[1:,0]=v; A[1:,1:]=B
    C=np.zeros((m,m,m))
    for x in range(m-1):
      for y in range(m-1):
        C[0,1+x,1+y]+=A[y,x]; C[1+x,0,1+y]-=A[y,x]
    r=L.rho(C); H=np.array([[r[i]@(J@np.eye(m)[j]) for j in range(m)] for i in range(m)]); H=(H+H.T)/2
    print(n, 'Nij %.0e Jac %.0e'%(np.linalg.norm(L.nijenhuis(C,J)),np.linalg.norm(L.jacobi(C))), 'rho eig', np.round(np.linalg.eigvalsh(H),4))
