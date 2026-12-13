from grid import *
from univariate import curves
from collections import Counter
import json
@lru_cache(maxsize=2)
def combine(sign):
    T,G=numerical_tensors()
    Q=sorted(set(q for _,q,_,_ in T))
    B=sorted(set((pairs.index(p),q)for p,q,_,_ in G))
    A=np.zeros((len(pairs),len(Q)))
    i,j,v=[],[],[]
    for p,q,k,c in T:
        A[pairs.index(p),Q.index(q)]+=float(c)*sign**q[6]/(1+(p[0]!=p[1]))
    for p,q,k,c in G:
        i.append(B.index((pairs.index(p),q)));j.append(k);v.append(float(c)*sign**q[6]/(1+(p[0]!=p[1])))
    W=sp.csr_matrix((v,(i,j)),shape=(len(B),N))
    K=sp.csr_matrix((np.ones(len(B)),([j for j,q in B],np.arange(len(B)))),shape=(190,len(B)))
    return A,W,K,np.array(Q),np.array([q for p,q in B])
@lru_cache(None)
def tables(x,y,swap):
    M=np.zeros((9,2,6,3))
    for a,b in [(0,0),(0,1),(1,0),(1,1),(2,0),(3,0),(4,0),(5,0),(6,0),(8,0)]:
        M[a,b]=curves(F(x,Q),F(y,Q),swap,(a,b))
    return M
def corner(box):
    return product(*zip(box[:4],box[4:]))
def data(box):
    return [tables(x,y,i>=2)for i,(x,y)in enumerate(zip(box[:4],box[4:]))]
def coeffs(sign,box,Z):
    A,W,K,q,r=combine(sign)
    U=data(box)
    H=[];E=[];T=[]
    for j,M in enumerate(U):
        J=M[q[:,2*j],q[:,2*j+1],:,:]
        H.append(J[:,:,0]+J[:,:,1])
        E.append(J[:,:,2])
        T.append(M[r[:,2*j],r[:,2*j+1],:,:2])
    def kron(B):return np.einsum("ni,nj,nk,nl->nijkl",*B).reshape(len(q),-1)
    F0=kron(H)
    e0=kron([np.abs(x)+y for x,y in zip(H,E)])-abs(F0)
    A0=A@F0
    E0=abs(A)@e0
    U0=(W@(Z.T/unit)).reshape(len(r),2,2,2,2)
    U1=np.einsum("nabcd,nia->nibcd",U0,T[0])
    U2=np.einsum("nibcd,njb->nijcd",U1,T[1])
    U3=np.einsum("nijcd,nkc->nijkd",U2,T[2])
    U4=np.einsum("nijkd,nld->nijkl",U3,T[3])
    return A0-K@U4.reshape(len(r),-1),E0
ii,jj=np.triu_indices(19)
def matrixall(A,E):
    M=np.zeros((A.shape[1],19,19))
    M[:,ii,jj]=M[:,jj,ii]=A.T
    penalty=np.zeros((19,A.shape[1]))
    for i,(r,s)in enumerate(pairs):
        penalty[r]+=E[i]
        if s!=r:penalty[s]+=E[i]
    j=np.arange(19)
    M[:,j,j]-=penalty.T
    return M
def evaluate(sign,box,Z):
    A,E=coeffs(sign,box,Z)
    B=matrixall(A,E)
    return np.linalg.eigvalsh(B)[:,0].reshape((6,)*4)
def value(c):
    z=np.array([1.,5.,10.,10.,5.,1.])/32.
    return np.einsum("ijkl,i,j,k,l->",c,z,z,z,z)
def boxes(n,sign,order=4):
    for a,b,c,t in product(range(n),repeat=4):
        if a>b:continue
        L=(Q//(2*n),Q//(2*n),Q//n,Q//n)
        base=tuple(x*y for x,y in zip([a,b,c,t],L))
        yield sign,base+tuple(x+y for x,y in zip(base,L))
def encode(db,sign,box):
    A=[get(db,((sign+1)//2,)+x) for x in corner(box)]
    return np.array(A)if all(x is not None for x in A)else None
def sample(n,limit=60):
    db=connect()
    tasks=list(boxes(n,1))+list(boxes(n,-1))
    np.random.default_rng(42).shuffle(tasks)
    out=[];t0=time.perf_counter()
    for sign,box in tasks:
        Z=encode(db,sign,box)
        if Z is None:continue
        u=time.perf_counter()
        A,E=coeffs(sign,box,Z)
        u1=time.perf_counter()
        M=matrixall(A,E)
        u2=time.perf_counter()
        low=np.linalg.eigvalsh(M)[:,0].reshape((6,)*4)
        D=np.arange(19)
        E1=np.max(abs(matrixall(0*A,E)))
        w=np.array([1.,5.,10.,10.,5.,1.])/32.
        raw=matrixall(A,0*E)
        central=np.linalg.eigvalsh(np.einsum("ijklab,i,j,k,l->ab",raw.reshape(6,6,6,6,19,19),w,w,w,w))[0]
        verts=np.linalg.eigvalsh(raw.reshape(6,6,6,6,19,19)[::5,::5,::5,::5]).min()
        t=time.perf_counter()
        out.append([sign,*box,low.min(),central,E1,verts,u1-u,u2-u1,t-u2])
        if len(out)==limit:break
    print("sample",n,len(out),"s",time.perf_counter()-t0)
    if out:
        Y=np.array(out)
        print("success",sum(Y[:,9]>0),"center",sum(Y[:,10]>0),"vertex",sum(Y[:,12]>0))
        print("q25/med/q75",np.quantile(Y[:,9:],[.25,.5,.75],axis=0))
        np.savetxt("sample"+str(n)+".txt",Y,fmt="%.9g")
if __name__=="__main__":
    sample(4)
    sample(8)
