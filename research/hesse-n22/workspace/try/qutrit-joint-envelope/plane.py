import os
os.environ['FAST']='1'
from fast import *
from withplane import fit
class Program:
    def __init__(self,D,v):
        self.v=v
        d,s,L,nf=generate([D]*3,9,v,2)
        extra=[]
        for i in range(4):
            for m in [I,word(1)]:
                for _ in range(i):m=m*(2*xx-1)
                extra.append(flatten(cols(m.sym(),'Z',(1-v)/3)))
        d=d[:27]+extra+d[nf:]
        nf=35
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
        self.M,self.A,self.B,self.tr,self.sc,self.s=M,A,B,tr,sc,s
        self.cuts=[]
    def solve(self):
        M,A,B,tr,sc,s=self.M,self.A,self.B,self.tr,self.sc,self.s
        m=M.shape[1];nf=35
        obj=np.zeros(m+1);obj[-1]=-1
        if not self.cuts:self.cuts.append(np.r_[np.zeros(nf),1.])
        c=len(self.cuts)
        C=sparse.hstack([-sparse.csr_matrix(self.cuts),sparse.csr_matrix((c,m-nf-1)),np.ones((c,1))])
        Q=sparse.vstack([sparse.hstack([sparse.vstack([A,tr[None],B]),sparse.csr_matrix((A.shape[0]+1+B.shape[0],1))]),C]).tocsc()
        b=np.r_[np.zeros(A.shape[0]),100.,np.zeros(m-nf-1+c)]
        cones=[cl.ZeroConeT(A.shape[0]),cl.NonnegativeConeT(1)]+[cl.PSDTriangleConeT(k) if k>1 else cl.NonnegativeConeT(1) for k in s]+[cl.NonnegativeConeT(c)]
        opt=cl.DefaultSettings();opt.verbose=False;opt.max_threads=4
        res=cl.DefaultSolver(sparse.csc_matrix((m+1,m+1)),obj,Q,b,cones,opt).solve()
        x=np.array(res.x[:-1])*sc
        return x,res.x[-1],max(abs(M@x)),str(res.status)
def run(D,v,l,h,N,loops):
    t0=perf_counter();P=Program(D,v);best=-100
    # At equal weights, take a Hesse pair and symmetric complementary costs.
    from withplane import edge
    P.cuts.append(4/3*edge(np.eye(36),1/9,1/9,.25,.375,.375,1,1))
    for it in range(loops):
        x,u,e,status=P.solve()
        if u<1e-6 or e>1e-3:
            print(it,status,'upper',u,'err',e,flush=True);break
        T=x[:36]
        z,c,mx,k=fit(T,v,l,h,N,N)
        val=z-3*mx
        print(it,status,'ub %.7g err %.2g lp %.6g cut %.6g viol %.2g iter %d time %.2f'%(u,e,z,T@c,mx,k,perf_counter()-t0),flush=True)
        if val>best:
            best=val;np.savez('plane%s_%s_%s.npz'%(D,v,l),x=x,T=T,margin=val,cuts=P.cuts)
        P.cuts.append(c)
        if u-val<1e-5 or val>1e-4:break
if __name__=='__main__':run(int(sys.argv[1]),*map(float,sys.argv[2:5]),*map(int,sys.argv[5:7]))
