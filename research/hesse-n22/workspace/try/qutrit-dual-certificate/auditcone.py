"""Verify the ambient dual exactly. Floating arithmetic proposes a basis only.
The signed columns have value zero except the target (value one). Each full
Gram matrix must have a certified null space and positive definite quotient.
"""
import numpy as np
from scipy import sparse
import os,json,gzip,sys
if not __debug__:raise RuntimeError('Assertions required')
def layers(tag):
    a=0
    for j in range(3,5+(tag=='f')):
        d=json.load(open(tag+str(j)+'.json'))
        b=a+len(d['keys'])
        T=sparse.load_npz(('p3' if j==3 else tag+str(j))+'.npz')
        assert T.shape[1]<=b-a and sum(n*(n+1)//2 for n in d['sizes'])==T.shape[0]
        T.resize(T.shape[0],b-a)
        yield j,d,T,slice(a,b)
        a=b
def apply(A,y):
    # Object arrays keep signed integers of arbitrary precision.
    assert A.format=='csr' and A.dtype==np.int64 and y.dtype==object
    assert A.shape[1]==len(y)
    assert all(type(z)==int for z in y)
    w=np.zeros(A.shape[0],dtype=object)
    r=A.indptr
    non=np.flatnonzero(r[:-1]!=r[1:])
    for a in range(0,len(non),5000):
        i=non[a:a+5000]
        l=r[i[0]];h=r[i[-1]+1]
        z=A.data[l:h].astype(object)*y[A.indices[l:h]]
        w[i]=np.add.reduceat(z,r[i]-l)
    assert all(type(z)==int for z in w)
    return w
def pd(M):
    if not len(M):return
    if len(M)==1:
        assert M[0,0]>0
        return
    # Symmetric diagonal dominance with strictly positive diagonal
    # implies positivity. Choose integer columns with an eigensolver.
    if min(2*M.diagonal()-abs(M).sum(axis=1))>0:return
    q=np.linalg.eigh(np.asarray(M,dtype=np.float64))[1]
    R=np.rint(q*2**48).astype(np.int64).astype(object)
    H=R.T@M@R
    assert min(2*H.diagonal()-abs(H).sum(axis=1))>0
def psd(M,N):
    n=len(M)
    if not len(N):
        pd(M)
        return n
    assert all(len(z)==n and all(type(b)==int for b in z) for z in N)
    A=np.array(N,dtype=object)
    assert not (A@M).any()
    # Find a nonsingular diagonal minor in the proposed kernel rows.
    mask=np.count_nonzero(A,axis=0)==1
    remove=[]
    for z in A:
        ends=np.flatnonzero(mask&(z!=0))
        assert len(ends)>0
        remove.append(ends[0])
    keep=sorted(set(range(n))-set(remove))
    assert len(keep)+len(N)==n
    pd(M[np.ix_(keep,keep)])
    return len(keep)
def get(tag):
    L,y=json.load(gzip.open(tag+'-exact.gz'))
    assert type(L)==int and L>0 and all(type(z)==int for z in y)
    return L,np.array(y,dtype=object)
def test(tag):
    assert tag in ('p','f')
    L,y=get(tag)
    C=sparse.load_npz(tag+'c.npz')
    den=json.load(open(tag+'c.json'))
    assert all(type(z)==int and z>0 for z in den)
    w=apply(C,y)
    assert len(w)==len(den)
    assert not w[:-1].any() and w[-1]==den[-1]*L
    print(tag,"denominator",L,"free columns",len(w),"target",1,flush=True)
    total=0;rank=0
    bases=json.load(gzip.open(tag+'-kernels.gz'))
    for j,d,T,s in layers(tag):
        K=bases[str(j)];q=d['sizes']
        assert len(d['scales'])==len(q) and all(type(a)==int and a>0 for a in d['scales'])
        t=apply(T,y[s]);a=0;r=0;sing=0
        for i,n in enumerate(q):
            h=n*(n+1)//2
            m=np.zeros((n,n),dtype=object);p,b=np.tril_indices(n)
            m[p,b]=m[b,p]=t[a:a+h];a+=h
            f=psd(m,K.get(str(i),[]))
            r+=f;sing+=int(f<n)
        assert a==len(t)
        print("layer",j,"blocks",len(q),"singular",sing,"rank",r,"of",sum(q),"terms",T.nnz,flush=True)
        total+=len(q);rank+=r
    assert s.stop==len(y)
    print("verified exact dual at 191/250, blocks",total,"rank",rank,"upper bound on signed objective",0)
    print("PASS")
if __name__=="__main__":test(sys.argv[1])
