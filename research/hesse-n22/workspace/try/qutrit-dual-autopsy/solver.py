"""Blockwise primal-dual search for Gram matrices with shared unconstrained coefficients."""
from stream import *
from scipy.linalg.lapack import dpstrf
class Chol:
    def __init__(self,H):
        self.H=H
        self.d=d=1/np.sqrt(np.maximum(H.diagonal(),1e-30))
        K=(sym(H)*d[None,:])*d[:,None];reg=0
        for _ in range(12):
            try:
                self.L=la.cho_factor(K+reg*np.eye(len(K)),lower=True,check_finite=False)
                self.reg=reg
                return
            except la.LinAlgError:reg=max(1e-15,reg*10)
        raise la.LinAlgError()
    def solve(self,f):
        d=self.d if f.ndim==1 else self.d[:,None]
        return d*la.cho_solve(self.L,d*f,check_finite=False)
    def lower(self,C):
        return la.solve_triangular(self.L[0],self.d[:,None]*C,lower=True,check_finite=False)
class Block:
    def __init__(self,P,cap=100):
        C,B,sizes,self.keys,self.sc,trace,ix=P
        self.P=P[:2];C=C[ix];B=B[ix]
        d=1/np.maximum(np.sqrt((C*C).sum(1)+np.asarray(B.multiply(B).sum(1))[:,0]),1e-20)
        C=C*d[:,None];B=sparse.diags(d)@B
        H=(B@B.T).toarray()
        L,p,r,ok=dpstrf(H,tol=2e-11,lower=1)
        p=p-1
        take=np.sort(p[:r]);drop=p[r:]
        if len(drop):
            K=H[drop][:,take]
            self.constraints=C[drop]-K@Chol(H[take][:,take]).solve(C[take])
        else:self.constraints=np.zeros((0,C.shape[1]))
        self.indices=ix,take,drop,d
        self.return_d=Chol(H[take][:,take]).solve(K.T) if len(drop) else np.empty((len(take),0))
        self.C=np.vstack([C[take],np.zeros(C.shape[1])])
        d=1/np.sqrt(np.dot(trace,trace)+1.)
        self.b=np.zeros(r+1);self.b[-1]=cap*d
        A=self.A=sparse.bmat([[B[take],sparse.csr_matrix((r,1))],[sparse.csr_matrix(d*trace[None]),sparse.csr_matrix([[d]])]],format='csc')
        print('cone rank',r,'dropped',len(drop),'norm',np.linalg.norm(self.constraints),'dim',A.shape,flush=True)
        a=0
        inds=defaultdict(list);row=defaultdict(list)
        A.eliminate_zeros()
        for n in list(sizes)+[1]:
            l=n*(n+1)//2
            y=np.unique(A.indices[A.indptr[a]:A.indptr[a+l]])
            if not len(y):y=np.array([0],int)
            key0=n,round(4*np.log2(len(y)))
            nb=max(1,int(3.e6/(len(y)*n*n+len(y)**2)))
            key=key0[0],key0[1],int(a//max(nb*l,1)) if n>=12 else 0
            inds[key].append(np.arange(a,a+l));row[key].append(y);a+=l
        assert a==A.shape[1]
        stats=np.zeros(3)
        self.groups=[Temporary(k[0],np.stack(ix),row[k],A,stats) for k,ix in inds.items()]
        self.rank=sum(sizes)+1
        self.I=np.zeros(a)
        for g in self.groups:g.put(g.I,self.I)
        self.H=np.zeros_like(np.empty((len(self.b),len(self.b))))
        self.normb=max(1.,np.linalg.norm(self.b))
    def init(self,Z,d):
        self.C=self.C@Z
        self.x=self.I*(2*self.normb/np.sqrt(self.rank))
        self.s=self.I*(2*max(1.,np.linalg.norm(d))/np.sqrt(self.rank))
        self.y=np.zeros_like(self.b)
        self.r=np.empty_like(self.x);self.dx=np.empty_like(self.x);self.ds=np.empty_like(self.x)
    def residuals(self,z):
        self.rd=-self.A.T@self.y-self.s
        self.rp=self.b-self.A@self.x-self.C@z
        return np.linalg.norm(self.rp)/self.normb,np.linalg.norm(self.rd)
    def setup(self):
        self.H.fill(0.)
        for h in self.groups:h.decompose(self.x,self.s,self.H)
        self.K=Chol(self.H)
        W=self.K.lower(self.C)
        return W.T@W
    def rhs(self,sig):
        for h in self.groups:
            h.rhs(self.rd,self.r,sig)
            h.forward(self.r,None)
        self.f=self.rp-self.A@self.r
        return self.C.T@self.K.solve(self.f)
    def step(self,dz):
        f=self.f-self.C@dz
        self.dy=self.K.solve(f)
        v=self.A.T@self.dy
        a1=a2=-1.e-15
        for h in self.groups:
            h.back(None,v)
            v1,v2=h.direction(v,self.dx,self.ds)
            a1=min(a1,v1);a2=min(a2,v2)
        return -1/a1,-1/a2
    def update(self,a,b):
        self.x+=a*self.dx;self.s+=b*self.ds;self.y+=b*self.dy
def solve(problem,itmax=90,tol=1.e-8,cap=100):
    t0=clock()
    N=problem[0][0].shape[1]
    blocks=[Block(P,cap) for P in problem]
    D=np.vstack([b.constraints for b in blocks])
    Z=np.eye(N)
    if len(D):
        _,s,Vh=la.svd(D,full_matrices=True)
        r=sum(s>1.e-7);Z=Vh[r:].T
        print('null',r,'of',N,'cut',s[max(0,r-1):r+2],flush=True)
    F=np.vstack([b.C@Z for b in blocks])
    U,s,Vh=la.svd(F,full_matrices=False)
    r=sum(s>1.e-9)
    Z=Z@(Vh[:r].T/s[:r])
    d=-Z[-1]
    n=sum(b.rank for b in blocks)
    for b in blocks:b.init(Z,d)
    print('shared',r,'cost norm',np.linalg.norm(d),'rank',n,'built',clock()-t0,flush=True)
    assert np.linalg.norm(d)>1e-9
    z=np.zeros_like(d)
    best=1e30
    for it in range(itmax):
        f=z@d;g=sum(b.y@b.b for b in blocks)
        rz=d-sum(b.C.T@b.y for b in blocks)
        mu=sum(b.x@b.s for b in blocks)/n
        resid=np.array([b.residuals(z) for b in blocks])
        r1,r2=resid.max(0);r2=max(r2,np.linalg.norm(rz))/(1+np.linalg.norm(d))
        err=max(r1,r2,abs(f-g)/(1+abs(f)+abs(g)))
        if err<best:
            best=err;sol=Z@z,[b.x[:-1].copy() for b in blocks],it
            witness=[b.y.copy() for b in blocks]
        print('%2d %.6g %.6g %.2g %.2g %.2g t%.3f'%(it,f,g,r1,r2,mu,clock()-t0),flush=True)
        if err<tol or err>max(1e-5,50*best):break
        try:
            L=Chol(sum(b.setup() for b in blocks))
            def step(sig):
                dz=L.solve(sum(b.rhs(sig) for b in blocks)-rz)
                a1,a2=np.min([b.step(dz) for b in blocks],axis=0)
                return dz,a1,a2
            _,a1,a2=step(0.)
            m_aff=sum((b.x+min(1,a1)*b.dx)@(b.s+min(1,a2)*b.ds) for b in blocks)/n
            sigma=min(.9,max(0,m_aff/mu)**3)
            dz,a1,a2=step(sigma*mu)
            a=min(1.,.985*a1);b1=min(1.,.985*a2)
            z+=a*dz
            for b in blocks:b.update(a,b1)
        except (la.LinAlgError,ValueError) as e:
            print('break',str(e),flush=True)
            break
    z,x,it=sol
    import recover
    recover.export(problem,blocks,witness,D,it,z,x)
    errs=[]
    for b,X in zip(blocks,x):
        C,A=b.P
        H=np.abs(C@z+A@X)
        errs.append([np.max(H),np.sum(H)])
    print('est',z[-1],'iter',it,'residuals',np.array(errs).ravel(),'time',clock()-t0,flush=True)
    if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),z=z,x=np.concatenate([X*b.sc for b,X in zip(blocks,x)]),errs=errs)
    return z,x
if __name__=='__main__':
    import sdp
    P=sdp.wt.info(sdp.gram(2,0,(1-.73)/3,.4,10,8,6,2))
    solve([P])
