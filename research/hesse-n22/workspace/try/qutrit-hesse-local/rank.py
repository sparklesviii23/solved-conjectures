import numpy as np
from itertools import combinations
w=np.exp(2j*np.pi/3);t=(1+4*np.cos(np.pi/9))/6;al=(1-t)/3
V=np.array([np.roll([1,-w**j,0],i) for i in range(3) for j in range(3)])/np.sqrt(2)
P=np.array([np.outer(x,x.conj()) for x in V])
Q=np.eye(3)-P
def block(i,b):
    R=np.outer(b,b.conj())-al*np.eye(3)
    return R-P[i]@R@P[i]
def gram(A):
    return np.einsum('tijk,sikj->ts',A,A).real
L=[]
for ix in combinations(range(9),3):
    X=V[list(ix)].T
    if abs(np.linalg.det(X))<.1:continue
    a,_,b=np.linalg.svd(X);U=a@b
    m=np.zeros((9,3,3),complex)
    for i,y in zip(ix,U.T):m[i]=block(i,y)
    L.append(m)
L=np.array(L)
print(np.linalg.norm(L.sum(0)))
for A in (L,Q@L@Q,L-Q@L@Q):
    y=np.linalg.eigvalsh(gram(A))
    print(np.unique(np.round(y,9),return_counts=True))
