"""Blockwise assembly of the Newton system for sparse Gram identities."""
from solve import *
from schur import Group,tr,sym
import schur
from collections import defaultdict
class LocalGroup(Group):
    def __init__(self,n,inds,rows,A,stats):
        self.n=n;self.inds=inds
        a,b=np.tril_indices(n)
        self.ab=a,b;self.scale=np.where(a==b,1.,np.sqrt(2.))
        self.I=np.broadcast_to(np.eye(n),(len(inds),n,n)).copy()
        size=max(map(len,rows))
        self.rows=ix=np.zeros((len(rows),size),int)
        K=np.zeros((len(inds),size,len(a)))
        for k,r in enumerate(rows):
            ix[k,:len(r)]=r
            B=A[:,inds[k]]
            K[k,:len(r)]=B[r].toarray()
        self.A=np.zeros((len(inds),size,n,n))
        self.A[:,:,a,b]=K/self.scale
        self.A[:,:,b,a]=K/self.scale
        stats[0]+=self.A.size;stats[1]+=len(inds)*size*size;stats[2]+=K.size*size
    def decompose(self,x,s,H):
        X=self.unpack(x);S=self.unpack(s)
        if self.n==1:
            self.G=(X/S)**.25;self.g=1/self.G
            self.d=np.sqrt(X*S)[:,:,0]
        else:
            L=np.linalg.cholesky(X);R=np.linalg.cholesky(S)
            U,self.d,Vt=np.linalg.svd(tr(R)@L,full_matrices=False)
            Dinv=1/np.sqrt(self.d[:,None,:])
            self.G=(L@tr(Vt))*Dinv
            self.g=(R@U)*Dinv
        a,b=self.ab
        G=self.G[:,None]
        T=tr(G)@self.A@G
        self.B=B=np.ascontiguousarray(T[:,:,a,b]*self.scale)
        HH=B@tr(B)
        schur_add(H,self.rows,HH)
    def forward(self,r,h):
        y=(self.B@r[self.inds,None])[:,:,0]
        np.add.at(h,self.rows.ravel(),y.ravel())
    def back(self,y,out):
        out[self.inds]=(tr(self.B)@y[self.rows,None])[:,:,0]
def schur_add(H,ix,HH):
    np.add.at(H,(ix[:,:,None],ix[:,None,:]),HH)
if os.getenv('DYLIB'):
    import ctypes as ct
    func=ct.CDLL(os.path.realpath(os.getenv('DYLIB'))).scatter
    func.argtypes=[ct.c_void_p,ct.c_void_p,ct.c_void_p,ct.c_int,ct.c_int,ct.c_int]
    func.restype=None
    def schur_add(H,ix,HH):
        assert HH.flags.c_contiguous and ix.flags.c_contiguous and H.flags.c_contiguous
        func(H.ctypes.data,ix.ctypes.data,HH.ctypes.data,len(H),*ix.shape)
class SparseIP:
    def __init__(self,A,Z,b,c,sizes):
        # Transform equalities after forming the sparse quadratic forms
        A=A.tocsc();A.eliminate_zeros()
        H=Z.T@((A@A.T)@Z)
        R=la.cholesky(H,lower=True)
        self.T=la.solve_triangular(R,Z.T,lower=True)
        self.A=A;self.b=self.T@b;self.c=c
        self.normb=max(1.,np.linalg.norm(self.b));self.normc=max(1.,np.linalg.norm(c))
        a=0;inds=defaultdict(list);row=defaultdict(list);raw=0
        for n in sizes:
            l=n*(n+1)//2
            r=np.unique(A.indices[A.indptr[a]:A.indptr[a+l]])
            if not len(r):r=np.array([0],int)
            key=n,round(4*np.log2(len(r)))
            inds[key].append(np.arange(a,a+l));row[key].append(r);a+=l;raw+=len(r)*n*n
        assert a==A.shape[1]
        stats=np.zeros(3)
        self.groups=[LocalGroup(k[0],np.stack(ix),row[k],A,stats) for k,ix in inds.items()]
        print('sparse batches',len(self.groups),'storage',stats,'raw',raw,flush=True)
        self.rank=sum(sizes)
        self.I=np.zeros_like(c)
        for g in self.groups:g.put(g.I,self.I)
    def solve(self,itmax=60,tol=5.e-9,verbose=False):
        A,b,c=self.A,self.b,self.c;I=self.I;T=self.T
        x=I*(2*self.normb/np.sqrt(self.rank))
        s=I*(2*self.normc/np.sqrt(self.rank))
        y=np.zeros_like(b)
        H0=np.zeros((A.shape[0],A.shape[0]));r=np.empty_like(c);dx=np.empty_like(c);ds=np.empty_like(c)
        t0=clock();best=1.e30
        for it in range(itmax):
            rd=c-A.T@(T.T@y)-s;rp=b-T@(A@x)
            m=x@s/self.rank
            f=x@c;g=y@b
            r1=np.linalg.norm(rp)/self.normb;r2=np.linalg.norm(rd)/self.normc
            err=max(r1,r2,abs(f-g)/(1+abs(f)+abs(g)))
            if err<best:
                best=err;sol=x.copy(),y.copy(),s.copy(),f,g,err,it
            if verbose:print('%2d %.6g %.6g %.2g %.2g %.2g t%.3f'%(it,f,g,r1,r2,m,clock()-t0),flush=True)
            if err<tol or err>max(1e-5,50*best):break
            H0.fill(0.)
            try:
                for h in self.groups:h.decompose(x,s,H0)
            except np.linalg.LinAlgError:break
            H=sym(T@H0@T.T)
            d=1/np.sqrt(np.maximum(H.diagonal(),1e-26))
            H=(H*d[None,:])*d[:,None]
            reg=0.
            for k in range(10):
                try:
                    L=la.cho_factor(H+reg*np.eye(len(b)),lower=True)
                    break
                except la.LinAlgError:reg=max(1e-15,reg*10)
            else:break
            def step(sig):
                tmp=np.zeros(A.shape[0])
                for h in self.groups:h.rhs(rd,r,sig);h.forward(r,tmp)
                target=(rp-T@tmp)*d
                w=la.cho_solve(L,target)
                u=target-H@w
                if np.linalg.norm(u)>1.e-10*np.linalg.norm(target):w+=la.cho_solve(L,u)
                dy=d*w
                v=np.empty_like(c);yb=T.T@dy
                a1=a2=-1.e-15
                for h in self.groups:
                    h.back(yb,v)
                    e1,e2=h.direction(v,dx,ds)
                    a1=min(a1,e1);a2=min(a2,e2)
                return dy,-1/a1,-1/a2
            try:
                _,a1,a2=step(0.)
                m_aff=(x+min(1,a1)*dx)@(s+min(1,a2)*ds)/self.rank
                sigma=min(.9,max(0,m_aff/m)**3)
                dy,a1,a2=step(sigma*m)
                tau=.985
                alpha=min(1.,tau*a1);beta=min(1.,tau*a2)
                x+=alpha*dx;s+=beta*ds;y+=beta*dy
            except (np.linalg.LinAlgError,ValueError):break
        return sol
def build(problem,cap=100):
    shapes=[];Cs=[];Bs=[];sc=[];tr=[]
    for C,B,s,keys,scale,trace,ix in problem:
        shapes.extend(s);Cs.append(C[ix]);Bs.append(B[ix]);sc.append(scale);tr.append(trace)
    C=np.vstack(Cs);t=len(C);d=C.shape[1];b=np.zeros(t+1);b[-1]=cap
    C=np.vstack([C,np.zeros(d)])
    tr=np.concatenate(tr)
    A=sparse.bmat([[sparse.block_diag(Bs),sparse.csr_matrix((t,1))],[sparse.csr_matrix(tr[None]),sparse.csr_matrix([[1.]])]],format='csr')
    g=np.zeros(d);g[-1]=-1
    norm=1/np.maximum(np.sqrt((C*C).sum(1)+np.asarray(A.multiply(A).sum(1))[:,0]),1e-14)
    C=norm[:,None]*C;A=sparse.diags(norm)@A;b=b*norm
    U,s,Vt=la.svd(C,full_matrices=True)
    rank=sum(s>1.e-10)
    Z=U[:,rank:]
    inv=Vt[:rank].T@(U[:,:rank].T/s[:rank,None])
    y0=inv.T@g
    print('free rank',rank,'err',np.linalg.norm(g-C.T@y0),flush=True)
    assert np.linalg.norm(g-C.T@y0)<1.e-7
    H=Z.T@((A@A.T)@Z);rhs=Z.T@b
    _,R,p=la.qr(H,pivoting=True)
    ix=p[:sum(abs(R.diagonal())>1e-11)]
    print('eq rank',len(ix),'of',len(Z.T),'columns',A.shape[1],flush=True)
    Z=Z[:,ix]
    solver=SparseIP(A,Z,b,-A.T@y0,shapes+[1])
    return solver,lambda x:inv@(b-A@x),np.concatenate(sc)
def result(P,z,X):
    errs=[];k=0
    for C,B,s,keys,scale,trace,ix in P:
        x=X[k:k+len(scale)]
        err=np.abs(C@z+B@x)
        errs.append([max(err),np.linalg.norm(err,1),x@trace]);k+=len(scale)
    return np.array(errs)
def run(a,M,od,b,s,t,k=0,D=2,H=2,v=.75):
    t0=clock()
    params=(a,M,D,H,(1-v)/3,od,b,s,t,k)
    P=setup(*params)
    solver,free,sc=build(P)
    print('built',clock()-t0,flush=True)
    X,y,S,f,g,err,it=solver.solve(verbose=True,itmax=56,tol=2.e-8)
    z=free(X)
    errors=result(P,z,X)
    print('est',z[-1],'residuals',errors,'time',clock()-t0,flush=True)
    if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),z=z,x=X[:-1]*sc,errors=errors,params=params)
if __name__=='__main__':run(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:10]),*map(float,sys.argv[10:]))
