"""Exploratory floating relaxation, finite pair grid only."""
import os
os.environ['FAST']='1'
from fast import *
from weights import row
def joint(D,v,lo,hi):
    deg=[D]*3;n=9
    d,s,L,nf=generate(deg,n,v,2)
    extra=[]
    for i in range(4):
        for m in [I,word(1)]:
            for _ in range(i):m=m*(2*xx-1)
            extra.append(flatten(cols(m.sym(),'Z',(1-v)/3)))
    grid=np.linspace(lo,hi,7)
    d=d[:nf]+extra+[{}]*(3*len(grid))+d[nf:]
    nf+=len(extra)+3*len(grid)
    cuts=[]
    for i,p in enumerate(grid):
        for q,x,b in itertools.product(grid,np.linspace(0,1,7),[0,1]):
            if 9*p*q*x>(1-3*p)*(1-3*q)+1e-10:continue
            y=b*min(1-x,5/6)
            a=row(n,np.eye(29),0,p,q,x,y,1.)
            u=np.zeros(len(grid)*3);u[3*i:3*i+3]=a[1:4]
            cuts.append(np.r_[a[0],[q*(1-p)*(1-p-q)*(2*x-1)**j*t for j in range(4) for t in (1,y)],u])
    M,ids=matrix(d)
    m=M.shape[1];r=selection(M)
    sc=np.ones(m);tr=np.zeros(m)
    p=nf+1
    for b in s:
        for j in range(b):
            for i in range(j+1):
                if i==j:tr[p]=1
                else:sc[p]=1/np.sqrt(2)
                p+=1
    A=(M[r]@sparse.diags(sc)).tocsr()
    B=sparse.hstack([sparse.csr_matrix((m-nf-1,nf+1)),-sparse.eye(m-nf-1)])
    C=sparse.hstack([-sparse.csr_matrix(cuts),sparse.csr_matrix((len(cuts),m-nf))])
    Q=sparse.vstack([A,tr[None],C,B]).tocsc()
    obj=np.zeros(m);obj[nf]=-1
    b=np.r_[np.zeros(len(r)),100.,np.zeros(len(cuts)+m-nf-1)]
    cones=[cl.ZeroConeT(len(r)),cl.NonnegativeConeT(1+len(cuts))]+[cl.PSDTriangleConeT(k) if k>1 else cl.NonnegativeConeT(1) for k in s]
    opt=cl.DefaultSettings();opt.verbose=False;opt.max_threads=4
    res=cl.DefaultSolver(sparse.csc_matrix((m,m)),obj,Q,b,cones,opt).solve()
    x=np.array(res.x)*sc
    print(D,v,lo,hi,res.status,'margin',x[nf],'error',max(abs(M@x)),'cut',min(cuts@x[:nf]),flush=True)
if __name__=='__main__':
    for D in [8,10]:
        for v in [.75,.72,.7,.68]:
            joint(D,v,0.,1/3)
