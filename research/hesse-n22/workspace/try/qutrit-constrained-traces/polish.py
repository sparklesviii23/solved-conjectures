from conecheck import *
import scipy.optimize as opt
class Project:
    def __init__(self,M,sc,s):
        self.M=M
        self.s=s
        self.sc=sc
        seq={}
        k=0
        for b in s:
            j=k+b*(b+1)//2
            seq.setdefault(b,[]).append(np.arange(k,j))
            k=j
        self.seq=[(b,np.array(ind),np.tril_indices(b)) for b,ind in seq.items()]
    def clip(self,x):
        z=x*self.sc
        for b,ind,lo in self.seq:
            a=np.empty((len(ind),b,b));y=z[ind]
            a[:,lo[0],lo[1]]=y;a[:,lo[1],lo[0]]=y
            w,v=np.linalg.eigh(a)
            a=(v*w[:,None,:].clip(0.))@v.transpose(0,2,1)
            z[ind]=a[:,lo[0],lo[1]]
        return z/self.sc
def polish(src,out,maxiter=300):
    f=dict(np.load(src));R=float(f['R']);D=int(f['D'])
    M,t,s,keys,r,sc,tr,ind=data((0,0,0),D,[(1,R)],extra=0)
    B=(M[:,35:]@sparse.diags(sc)).tocsr()
    b=-(M[:,:35]@f['t'])
    A=B[r]
    # Whiten the equality map.
    L=la.cholesky((A@A.T).toarray(),lower=True)
    rhs=la.solve_triangular(L,b[r],lower=True)
    x0=f['x']/sc
    P=Project(M,sc,s)
    def forward(x):
        return la.solve_triangular(L,A@x,lower=True)
    def back(y):
        return A.T@la.solve_triangular(L,y,lower=True,trans='T')
    def pair(y):
        x=x0+back(y)
        z=P.clip(x)
        return (.5*((z-x0)@(z+x0))-y@rhs),forward(z)-rhs
    z=P.clip(x0)
    print('original residual',max(abs(B@x0-b)),np.linalg.norm(z-x0),'clip',max(abs(B@z-b)),np.linalg.norm(B@z-b,1),flush=True)
    y=np.zeros(len(r));t0=now()
    for cnt in range(3):
        q=opt.minimize(pair,y,method='L-BFGS-B',jac=True,options=dict(ftol=1.e-30,gtol=1e-13,maxcor=50,maxiter=maxiter))
        y=q.x
        w=P.clip(x0+back(y))
        print('polish',q.nit,q.message,'change',np.linalg.norm(w-x0),'res',max(abs(B@w-b)),np.linalg.norm(B@w-b,1),'time',now()-t0,flush=True)
        f['x']=w*sc;np.savez(out,**f)
        if np.linalg.norm(B@w-b,1)<1e-6 or q.nit<10:break
if __name__=='__main__':polish(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
