"""Independent geometric cones at nodes of a quadratic Bernstein basis in u,v."""
from harmonic import *
from scipy import sparse
import scipy.linalg as la
import numpy as np
from time import perf_counter as clock
def auxiliary(al):
    md='min2'
    yield from signblocks(md)
    yield from capblocks(md)
    yield from ids(md)
    yield from more(md)
    yield from capop()
    if int(env('LOC','4')):yield from low(int(env('LOC','4')),al,md)
    yield from extra()
def directions(d,al):
    for mode,i,j in orbits(c):
        for ib,(sz,ms) in enumerate(atable(d,mode=='R')):
            cols=[]
            for M in ms:
                a,b=apply2(mode,i,j,M,al)
                cols.append({**{(0,*k):t for k,t in a.items()},**{(1,*k):t for k,t in b.items()}})
            yield (mode,i,j,ib),sz,cols
def co(i,lo,hi):
    return [1.,(i*hi+(2-i)*lo)/2.,hi**i*lo**(2-i)]
def rankselect(C,B):
    from scipy.linalg.lapack import dpstrf
    bar=sparse.hstack([sparse.csr_matrix(C),B]).tocsr()
    H=(bar@bar.T).toarray()
    d=1/np.maximum(np.sqrt(H.diagonal()),1.e-14)
    _,p,r,_=dpstrf(H*d[None,:]*d[:,None],tol=1.e-10,lower=1)
    return np.sort(p[:r]-1)
def setup(d,al):
    start=clock()
    t0,W,z,keys,sc,tr,ids=sdp.wt.assemble(auxiliary(al))
    _,M,ns,gn,gsc,gtr,mids=sdp.wt.assemble(directions(d,al))
    dic={}
    def index(a):return dic.setdefault(tuple(a),len(dic))
    jj=[index(q[2:]) for q in ids]
    ii=[index(q[1:]) for q in mids]
    N=len(dic)
    Q0=[sparse.csr_matrix(([1. if q[0]==o else 0. for q in mids],(ii,np.arange(len(ii)))),shape=(N,len(ii)))@M for o in (0,1)]
    E=Q0[0]+Q0[1];F=sparse.hstack(Q0).tocsr()
    print('base sizes',N,t0.shape,W.shape,E.shape,F.shape,'time',clock()-start,flush=True)
    lo=float(env('MIN','.1295'));hi=float(env('MAX','1'))
    cols=[];cones=[];weights=[]
    for j in range(3):
        for i in range(j+1):
            u,v=co(i,lo,hi),co(j,lo,hi)
            coefs=[u[q[0]]*v[q[1]] for q in ids]
            A=sparse.csr_matrix((coefs,(jj,np.arange(len(ids)))),shape=(N,len(ids)))
            Z=A@t0;Y=(A@W).tocsr();K=F if i!=j else E
            H=sparse.hstack([Y,K]).tocsr()
            take=rankselect(Z,H)
            cols.append(Z[take]);weights.append(Y[take]);cones.append(K[take])
            print(i,j,len(take),clock()-start,flush=True)
    C=np.vstack(cols)
    B=sparse.hstack([sparse.vstack(weights),sparse.block_diag(cones,format='csr')],format='csr')
    B.eliminate_zeros()
    p=(C,B,z+ns*9,keys+gn*9,np.r_[sc,np.tile(gsc,9)],np.r_[tr,np.tile(gtr,9)],np.arange(C.shape[0]))
    print('full',C.shape,B.shape,B.nnz,'time',clock()-start,flush=True)
    return p
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env('IT',48)),float(env('TOL',2.e-8)))
