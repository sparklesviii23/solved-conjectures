"""Floating reconstruction of the normal space from pair bases only."""
import numpy as np
from itertools import combinations
s=1/np.sqrt(3);d=np.sqrt(2/3);k=3+s;L=2*k-4/3
q=(L-np.sqrt(L*L-4/3*k*k))/(2*k*k)
p=np.sqrt(1-2*q);V=1-3*q;g=(1-s+d/p)/2
I=np.eye(3);F=np.diag([0,0,1.]);w=np.exp(2j*np.pi/3)
X=np.array([[1,0,0]]+[[s,d*w**i,0] for i in range(3)])
def op(x):return np.outer(x,x.conj())
P=np.stack([op(x) for x in X])
Q=[op(x) for x in I]
for i,j in combinations(range(3),2):
    Q.extend([op(I[i]+I[j])-Q[i]-Q[j], op(I[i]+1j*I[j])-Q[i]-Q[j]])
U=np.zeros((36,5,3,3),complex)
for i in range(36):U[i,i//9]=Q[i%9]
A=[];R=np.zeros((5,3,3),complex)
for i,j in combinations(range(4),2):
    x=X[i];y=X[j]*np.vdot(X[j],x)/s
    plus=(x+y)/np.sqrt(2+2*s);minus=(x-y)/np.sqrt(2-2*s)
    for z in [1,-1,1j,-1j]:
        t=np.sqrt(2*q)
        B=np.stack([(plus+p*minus+z*t*I[2])/np.sqrt(2),(plus-p*minus-z*t*I[2])/np.sqrt(2),t*minus-z*p*I[2]])
        assert np.linalg.norm(B@B.conj().T-I)<1.e-12
        G=[i,j,4]
        R[G]+=np.stack([op(e) for e in B])/24
        val=sum((e.conj()@U[:,a])@e for e,a in zip(B,G))
        if not A:ref=val
        A.append((val-ref).real)
        for a,b in combinations(range(3),2):
            y=(B[a].conj()@(U[:,G[a]]-U[:,G[b]]))@B[b]
            A.extend([y.real,y.imag])
E=np.stack([*list(P/2),F]);D=V*E+q*E.trace(axis1=1,axis2=2)[:,None,None]*I
print('24 bases, simulation residual',np.linalg.norm(D-R))
A=np.stack(A);sv=np.linalg.svd(A,compute_uv=False)
print(A.shape,'stationarity rank',np.linalg.matrix_rank(A),'bottom singular values',sv[-5:])
assert np.linalg.norm(D-R)<1.e-12 and sv[-3]>.01 and sv[-2]<1.e-12
for Z in [P+g*F,np.stack([I]*4)]:
    basis=U.reshape(36,-1).T
    coef=np.linalg.lstsq(basis,np.vstack([Z,F[None]*0]).ravel(),rcond=None)[0]
    print('proposed direction residual',np.linalg.norm(A@coef))
    assert np.linalg.norm(A@coef)<1.e-12
