"""Independent double-precision diagnostic. The proof uses verify.py."""
from itertools import product,combinations,permutations
import numpy as np
def adj(A):return A.conj().T
def P(x):return np.outer(x,x.conj())
def q(x,A):return np.vdot(x,A@x).real
def polar(X):
    U,s,V=np.linalg.svd(X,full_matrices=False)
    return U@V
I=np.eye(3,dtype=complex)
F=I[:,2];H=I-P(F)
V=[I[:,0]]
V.extend(np.array([1,np.sqrt(2)*np.exp(2j*np.pi*k/3),0])/np.sqrt(3) for k in range(3))
V.extend([F,F])
A=[H-P(x)+.2*P(F) for x in V[:4]]+[.12*H,.12*H]
eps=1.e-5
for j in range(2):
    x=V[j]
    U=I+(np.sqrt(1-eps**2)-1)*(P(x)+P(F))+eps*(np.outer(F,x.conj())-np.outer(x,F.conj()))
    for i in [j,j+4]:
        V[i]=U@V[i]
        A[i]=U@A[i]@adj(U)
A,V=np.array(A),np.array(V)
S=A.trace(axis1=1,axis2=2).real
alpha=(1-(1+4*np.cos(np.pi/9))/6)/3
C=A-alpha*S[:,None,None]*I
print('resolution residual',np.linalg.norm(sum(P(v) for v in V)-2*I))
print('independent ray projectors',np.linalg.matrix_rank(np.stack([P(v).ravel() for v in V])))
print('annihilation residual',max(np.linalg.norm(a@v) for a,v in zip(A,V)))
print('minimum cost eigenvalue',np.linalg.eigvalsh(A).min())
assert np.linalg.norm(sum(P(v) for v in V)-2*I)<1.e-13
assert np.linalg.matrix_rank(np.stack([P(v).ravel() for v in V]))==6
assert max(np.linalg.norm(a@v) for a,v in zip(A,V))<1.e-13
assert np.linalg.eigvalsh(A).min()>-1.e-13
def value(U,labels):return sum(q(v,C[i]) for v,i in zip(U.T,labels))
L=range(6)
binary=min(np.trace(C[i]).real+np.linalg.eigvalsh(C[j]-C[i])[0] for i,j in product(L,repeat=2))
print('minimum binary loss',binary)
anchors=[]
for v in V:
    U=np.linalg.qr(np.column_stack([v,I]))[0][:,1:]
    for i,j,k in product(L,repeat=3):
        J=adj(U)@C[j]@U
        K=adj(U)@C[k]@U
        anchors.append(q(v,C[i])+np.trace(K).real+np.linalg.eigvalsh(J-K)[0])
print('all fixed first rays and labels',len(anchors),'minimum loss',min(anchors))
rng=np.random.default_rng(42)
losses=[]
for ids in combinations(L,3):
    R=V[list(ids)].T
    for ds in [np.ones(3),*np.exp(rng.uniform(-7,7,(500,3)))]:
        losses.append(value(polar(R*ds),ids))
print('weighted polars sampled',len(losses),'minimum loss',min(losses))
a,d=V[2],V[3];d=d*np.exp(-1j*np.angle(np.vdot(a,d)))
plus=(a+d)/np.linalg.norm(a+d);minus=(a-d)/np.linalg.norm(a-d)
t=1/8
l=plus/np.sqrt(2)
r=np.sqrt(.5-t)*minus+np.sqrt(t)*F
U=np.column_stack([l+r,l-r,np.sqrt(2*t)*minus-np.sqrt(1-2*t)*F])
assert np.linalg.norm(adj(U)@U-I)<1.e-12
esc=value(U,[2,3,4])
print('tilted loss',esc)
assert min(binary,min(anchors),min(losses))>1/4000 and esc<-3/500
print('PASS')
