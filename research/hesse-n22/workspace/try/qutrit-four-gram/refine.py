"""Refine a simultaneous Gram point by reflected projections."""
import split
from fit import *
import scipy.sparse as sp,scipy.linalg as la
def refine(src,niter,d,inc,v,m,a,b,c):
    al=(1-v)/3
    P=joint(d,inc,al,m,float(os.getenv('TOP',1))*(1/al-2),a,b,c)
    dat=np.load(src);z=dat['z'];x=dat['x'];nf=len(z)
    print('start',z[-1],len(x),len(z),flush=True)
    t0=clock()
    sc=np.r_[np.ones(nf),np.concatenate([t[4] for t in P])]
    A=sp.hstack([sp.csr_matrix(np.vstack([t[0] for t in P])),sp.block_diag([t[1] for t in P])],format='csr')
    i=np.r_[P[0][-1],P[1][-1]+len(P[0][0])]
    h=A[i];d1=1/np.maximum(np.sqrt(np.asarray(h.multiply(h).sum(1))[:,0]),1e-14)
    h=(sp.diags(d1)@h).tocsr()
    H=(h@h.T).toarray()
    L,p,r,ok=solver.dpstrf(H,tol=5.e-13,lower=1)
    J=p[:r]-1;C=h[J];R=la.cho_factor(H[J][:,J])
    print('rank',r,'dropped',len(p)-r,'time',clock()-t0,flush=True)
    groups={}
    t=nf
    for M in P:
        for b in M[2]:
            k=np.empty((b,b),int)
            l,w=np.tril_indices(b)
            k[l,w]=k[w,l]=np.arange(t,t+len(l));t+=len(l)
            groups.setdefault(b,[]).append(k)
    assert t==len(sc)
    groups=[np.array(t) for t in groups.values()]
    def lin(x):
        return x-C.T@la.cho_solve(R,C@x,check_finite=False)
    def cone(x):
        y=x*sc
        for t in groups:
            w,v=np.linalg.eigh(y[t]);y[t]=(v*w.clip(0)[:,None,:])@v.transpose(0,2,1)
        return y/sc
    x=np.r_[z,x]/sc;best=-1e30
    for it in range(niter+1):
        y=cone(x);L=lin(2*y-x)
        x+=1.55*(L-y)
        if it in (0,1,2,5,10,20,50,niter) or it%100==0:
            res=abs(A@y)
            e1,e2=sum(res[:len(P[0][0])]),sum(res[len(P[0][0]):])
            net=84*y[nf-1]-8500*e1-8000*e2
            print(it,y[nf-1],e1,e2,net,la.norm(L-y),clock()-t0,flush=True)
            if net>best:
                best=net;np.savez(os.getenv('SAVE','pol'),z=y[:nf],x=(sc*y)[nf:])
            if net>.00015 and it>50:break
if __name__=='__main__':refine(sys.argv[1],*map(int,sys.argv[2:5]),*map(float,sys.argv[5:7]),*map(int,sys.argv[7:]))
