"""dec14-caterpillar-five.md. Python >=3.10, NumPy, assertions enabled.
Only integer arithmetic. Verifies the finite parts for all spine lengths at most five
after canonical spine extraction. Not an enumeration by tree order.
"""
import numpy as np
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial

p,m=11,5

def moments(T,J):
    # Unnormalized spine probabilities; divide out k−1 per leaf.
    # Coefficient i is [z^i], where a color j contributes exp(j z).
    exp=np.array([[x**i*pow(factorial(i),-1,p)%p for i in range(p)]for x in J],dtype=np.int64)
    leaves=(exp.sum(axis=0)-exp)*pow(len(J)-1,-1,p)%p
    M=exp.copy();W=[]
    for i in range(p):
        W.append(M)
        M=np.array([np.convolve(u,v)[:p]%p for u,v in zip(M,leaves)])
    W=np.stack(W)
    Y=W[T[:,0]]
    for t in range(1,m):
        A=Y.sum(axis=1,keepdims=True)-Y
        B=W[(T[:,t]-int(t<m-1))%p]
        for k in range(p):
            Y[:,:,k]=(A[:,:,:k+1]*B[:,:,k::-1]).sum(axis=2)%p
    return Y.sum(axis=1)%p

def table():
    T=np.indices((p,)*m,dtype=np.int64).reshape((m,-1)).T
    X=moments(T,[-3,-1,1,3])
    Y=moments(T,[-3,-1,1])+moments(T,[-3,-1,3])
    V=T[:,::2].sum(axis=1)-T[:,1::2].sum(axis=1)
    A=np.column_stack((T.sum(axis=1),V**2,X[:,2::2],Y[:,2::2]))%p
    assert A.shape==(p**m,12)
    return T,A

def canonical(x):
    while x and not x[0]:x=x[1:]
    while x and not x[-1]:x=x[:-1]
    return min(x,x[::-1])

def collisions(T,A):
    C={}
    for x,y in zip(T,A):
        z=canonical(tuple(int(i)for i in x))
        key=y.astype(np.uint8).tobytes()
        assert key not in C or C[key]==z
        C[key]=z
    print('words / distinct values',len(T),len(C),flush=True)
    assert len(C)==73931

def jac(A):
    # For degree <=p−1: f'(x)=−sum_{j!=0} f(x+j)/j.
    J=[]
    D=A.reshape((p,)*m+(-1,))
    for i in range(m):
        J.append((-sum(pow(j,-1,p)*np.roll(D,-j,axis=i)for j in range(1,p))).reshape(A.shape)%p)
    return np.stack(J,axis=-1)

def rank(J):
    # Simultaneous Gaussian elimination on a 3-array of small matrices.
    U=J.copy();n,d,cols=U.shape
    inv=np.array([0]+[pow(i,-1,p)for i in range(1,p)])
    h=np.zeros(n,dtype=int)
    for j in range(cols):
        t=np.argmax((U[:,:,j]!=0)*(np.arange(d)[None,:]>=h[:,None]),axis=1)
        good=(U[np.arange(n),t,j]!=0)&(t>=h)
        a=np.arange(n)[good];b=t[good];c=h[good]
        U[a,c],U[a,b]=U[a,b],U[a,c]
        V=U[a,c];V*=inv[V[:,j]][:,None]
        for i in range(d):
            z=U[a,i];U[a,i]=(z-z[:,[j]]*V)%p
        U[a,c]=V;h+=good
    return h

def jets(T,A):
    J=jac(A)
    def val(X,left=0):
        return ((X@(p**np.arange(X.shape[1]-1,-1,-1)))*p**(m-X.shape[1]-left)).astype(int)
    def col(X,i,j=None):
        k=X.shape[1];pad=max(0,-i,-j if j is not None else 0)
        assert max(k-1,i,j if j is not None else 0)+pad<m
        ids=val(X,pad)
        if j is None:return J[ids,:,i+pad]
        u=j+pad;inc=p**(m-u-1)
        H=np.zeros((len(ids),A.shape[1]),dtype=np.int64)
        for a in range(1,p):
            ix=ids+np.where(T[ids,u]+a>=p,a-p,a)*inc
            H-=J[ix,:,i+pad]*pow(a,-1,p)
        return H%p
    for k in range(1,m+1):
        X=T[(T[:,k:]==0).all(axis=1)&(T[:,0]>0)&(T[:,k-1]>0),:k]
        r=m-k
        for pal in (False,True):
            Y=X[((X==X[:,::-1]).all(axis=1))==pal]
            if not len(Y):continue
            if pal:
                U=[col(Y,i)for i in range(-r,(k+1)//2)]
                U+=[(col(Y,i,j)-col(Y,i,k-1-j))%p
                    for i in range(-r,k//2)for j in range(i,k//2)
                    if max(0,-i)+max(0,-j)<=r]
            else:
                U=[col(Y,i)for i in range(-r,m)]
            R=rank(np.stack(U,axis=-1))
            print('core',k,'palindrome',pal,'instances',len(Y),'columns',len(U),'min rank',min(R),flush=True)
            assert np.all(R==len(U))

@lru_cache(None)
def orbs(d):
    # Tuple of occupied positions, repeated according to power.
    S={}
    for t in combinations_with_replacement(range(m),d):
        if t[0]:continue
        key=tuple(t[-1]-e for e in reversed(t))
        if t<=key:S[t]=len(S)
    return S

def mul(x,y):
    X=[x,tuple(x[-1]-e for e in reversed(x))]
    Y=[y,tuple(y[-1]-e for e in reversed(y))]
    for u in set(X):
        for v in set(Y):
            for j in range(-m+1+u[-1],m-v[-1]):
                w=tuple(k-min(j,0)for k in sorted(u+tuple(i+j for i in v)))
                if w<=tuple(w[-1]-k for k in reversed(w)):yield w

def products(d):
    # Echelon basis H for products of lower positive degrees.
    A=orbs(d);H={}
    for e in range(1,d//2+1):
        for i,x in enumerate(orbs(e)):
            for j,y in enumerate(orbs(d-e)):
                if e==d-e and j<i:continue
                a=np.zeros(len(A),dtype=np.int64)
                for w in mul(x,y):a[A[w]]+=1
                a%=p
                while True:
                    r=np.flatnonzero(a)
                    if not len(r):break
                    h=r[0]
                    if h in H:a=(a-H[h]*a[h])%p
                    else:H[h]=(a*pow(int(a[h]),-1,p))%p;break
                if len(H)==len(A):return H
    return H

def zero(A):
    X=A.reshape((p,)*m+(-1,))
    V=np.zeros((p,p),dtype=np.int64)
    V[0,0]=1
    for k in range(1,p):
        V[k,:]=[-pow(j,p-1-k,p)%p for j in range(p)]
    # Tensor interpolation: V extracts coefficients on degrees 0,...,p−1.
    for i in range(m):
        X=np.moveaxis(X,i,0);X=np.tensordot(V,X,axes=1)%p;X=np.moveaxis(X,0,i)
    Q=[]
    dims=[]
    for d in range(1,13):
        S=orbs(d);H=products(d)
        dims.append(len(S)-len(H))
        print('origin degree',d,'orbits',len(S),'quotient dimension',dims[-1],flush=True)
        if d>4:
            assert len(H)==len(S)
            continue
        D=np.stack([X[tuple(y.count(i)for i in range(m))]for y in S])
        for k,h in sorted(H.items()):D=(D-h[:,None]*D[k])%p
        Q.extend([D[i]for i in range(len(S))if i not in H])
    assert dims==[1,4,4,3]+[0]*8
    Q=np.stack(Q)
    print('origin matrix rank',rank(Q[None])[0],flush=True)
    assert Q.shape==(12,12)and rank(Q[None])[0]==12

if __name__=='__main__':
    T,A=table()
    collisions(T,A)
    jets(T,A)
    zero(A)
