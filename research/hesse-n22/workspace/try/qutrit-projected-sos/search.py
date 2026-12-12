"""Conic search only. find strictly positive margin for distinct triples."""
from model import *
import numpy as np
from scipy import sparse
import scipy.linalg as la
import clarabel as cl
def matrix(data):
    ids={};r=[];c=[];z=[]
    for j,col in enumerate(data):
        for k,t in col.items():
            r.append(ids.setdefault(k,len(ids)));c.append(j);z.append(float(t))
    return sparse.csr_matrix((z,(r,c)),shape=(len(ids),len(data))),ids
def selection(A):
    gram=(A@A.T).toarray()
    _,r,p=la.qr(gram,pivoting=True)
    return sorted(p[:sum(abs(r.diagonal())>1e-8)])
def solve(deg,n=9,v=.75,pdeg=2,store=None):
    t0=perf_counter()
    d,s,L,nf=generate(deg,n,v,pdeg)
    M,ids=matrix(d)
    m=M.shape[1];r=selection(M)
    print(deg,n,v,M.shape,len(r),'build',round(perf_counter()-t0,2),flush=True)
    sc=np.ones(m);tr=np.zeros(m);E=[]
    p=nf+1
    for b in s:
        for j in range(b):
            for i in range(j+1):
                if i==j:tr[p]=1
                else:sc[p]=1/np.sqrt(2)
                p+=1
    A=(M[r]@sparse.diags(sc)).tocsr()
    # trace budget 100. No lower bound on blocks at feasibility stage
    B=sparse.hstack([sparse.csr_matrix((m-nf-1,nf+1)),-sparse.eye(m-nf-1)])
    Q=sparse.vstack([A,tr[None],B]).tocsc()
    obj=np.zeros(m);obj[nf]=-1
    b=np.r_[np.zeros(len(r)),100.,-float(os.getenv('EPS',0))*tr[nf+1:]]
    cones=[cl.ZeroConeT(len(r)),cl.NonnegativeConeT(1)]+[cl.PSDTriangleConeT(k) if k>1 else cl.NonnegativeConeT(1) for k in s]
    opt=cl.DefaultSettings();opt.verbose=bool(os.getenv('VERB'));opt.max_iter=200;opt.max_threads=4
    res=cl.DefaultSolver(sparse.csc_matrix((m,m)),obj,Q,b,cones,opt).solve()
    x=np.array(res.x)*sc
    print(res.status,'margin',x[nf],'error',max(abs(M@x)),'time',round(perf_counter()-t0,2),flush=True)
    if store:np.savez(store,x=x,deg=deg,n=n,v=v,pdeg=pdeg)
if __name__=='__main__':solve(list(map(int,sys.argv[1:4])),int(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]),sys.argv[7])
