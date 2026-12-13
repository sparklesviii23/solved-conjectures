from residual import *
from itertools import permutations
def audit(h):
    q,p=frame(5+h)
    V=outer(q,q);w=p*3
    T=np.array(list(permutations(range(6),3)))
    L=np.array([[l for l in range(6)if l not in j]for j in T])
    R=I-(col(w[T])*V[T]).sum(axis=1)
    Z=roots(R)
    U=np.linalg.solve(Z,np.swapaxes(q[L]*np.sqrt(w[L])[...,None],1,2))
    assert np.max(abs(adj(U)@U-I))<1.e-9
    B=outer(np.swapaxes(U,1,2),np.swapaxes(U,1,2))
    t0=np.einsum('tlij,kji->tlk',B,BI).real
    t0=t0@np.linalg.inv(np.einsum('tij,kji->tk',BI,BI).real)
    assert np.max(abs(np.einsum('tlk,kij->tlij',t0,BI)-B))<1.e-9
    A=channels(w[T],V[T],None,R,Z,3,2,1)
    proj=np.zeros((len(T),22,7))
    for j in range(3):
        proj[np.arange(len(T)),4*j,T[:,j]]=1.
        proj[np.arange(len(T)),12:21,L[:,j]]=t0[:,j]
    proj[:,21,6]=1.
    err=np.max(abs(np.einsum('tij,tjk->ik',A,proj)/len(T)))
    assert err<1.e-9
    print(h,A.shape,err)
if __name__=="__main__":
    for h in range(8):audit(h)
