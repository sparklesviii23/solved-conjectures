"""Compute a nonnegative quadratic bound for off-diagonal cost components."""
import numpy as np
from itertools import combinations
from scipy import sparse
from scipy.optimize import linprog
w=np.exp(2j*np.pi/3);t=(1+4*np.cos(np.pi/9))/6;al=(1-t)/3
V=np.array([np.roll([1,-w**j,0],-i) for i in range(3) for j in range(3)])/np.sqrt(2)
P=np.array([np.outer(x,x.conj()) for x in V])
Q=np.eye(3)-P
def gram(A):
    return np.einsum('tijk,sikj->ts',A,A).real
def basis():
    L=[];J=[]
    for ix in combinations(range(9),3):
        X=V[list(ix)].T
        if abs(np.linalg.det(X))<.1:continue
        a,_,b=np.linalg.svd(X);U=a@b
        m=np.zeros((9,3,3),complex)
        for i,y in zip(ix,U.T):m[i]=np.outer(y,y.conj())-t*P[i]-al*np.eye(3)
        L.append(m);J.append(ix)
    return np.array(L),J
L,J=basis()
H=np.zeros((72,9))
for i,j in enumerate(J):H[i,list(j)]=1
D=L-Q@L@Q
B=L+3*Q@L@Q
K=gram(B)
Ki=np.linalg.pinv(K,rcond=1e-8)
W=np.hstack((np.eye(72),-H))
F=Ki@gram(D)@Ki
Proj=np.eye(72)-K@Ki
def solve():
    v,U=np.linalg.eigh(K)
    print("eigenvalues B",np.unique(np.round(v,6),return_counts=True),flush=True)
    print("projection",np.unique(Proj.round(6),return_counts=True),flush=True)
    print("obs",np.unique(np.round(Proj@H,6),return_counts=True))
    print("rough",576*np.max(F)-48*np.min(F@H)+np.max(H.T@F@H))
    A=U[:,:17].T@W
    C=W.T@F@W
    n=len(C)
    a=np.r_[np.zeros(72),np.ones(9)]
    r,c=np.tril_indices(n)
    x=np.arange(len(r));i,j=np.where(r[:,None]==np.arange(n))
    k=r!=c
    M=sparse.csr_matrix((np.ones(n*n),(np.r_[n*r+c,n*c[k]+r[k]],np.r_[x,x[k]])),shape=(n*n,len(x)))
    G=sparse.vstack([sparse.kron(sparse.eye(n),sparse.csr_matrix(A))@M,(np.outer(a,a).reshape(1,-1)@M)])
    res=linprog(-C.ravel()@M,A_eq=G,b_eq=np.r_[np.zeros(n*17),1],options=dict(presolve=True),method='highs')
    print(res.message,-res.fun,flush=True)
    X=(M@res.x).reshape(n,n)
    print('positive',sum(res.x>1.e-7),np.linalg.eigvalsh(X)[[0,-1]])
    y=-res.eqlin.marginals
    T=y[:-1].reshape(n,17)@U[:,:17].T
    E=T@W
    E=y[-1]*np.outer(a,a)+(E+E.T)/2-C
    print("dual",y[-1],np.min(E),np.max(abs(T)),np.max(abs(E)),flush=True)
    np.savez('conic',T=T,C=C,X=X,E=E)
if __name__=="__main__":solve()
