"""Form a dense scaled Gram contribution only while accumulating its Schur product."""
from compact import *
import compact
class Temporary(Group):
    def __init__(self,n,inds,rows,A,stats):
        self.n=n;self.inds=inds
        a,b=np.tril_indices(n)
        self.ab=a,b;self.scale=np.where(a==b,1.,np.sqrt(2.))
        self.I=np.broadcast_to(np.eye(n),(len(inds),n,n)).copy()
        size=max(map(len,rows))
        self.rows=ix=np.zeros((len(rows),size),int)
        address=[];value=[]
        for k,r in enumerate(rows):
            ix[k,:len(r)]=r
            B=A[:,inds[k]][r].tocoo()
            row=(k*size+B.row)*n*n
            address.append((row+a[B.col]*n+b[B.col]).astype(np.int32))
            value.append(B.data/self.scale[B.col])
        self.addr=np.concatenate(address)
        self.values=np.concatenate(value)
        self.shape=(len(rows),size,n,n)
        stats[0]+=len(self.addr);stats[1]+=len(inds)*size*size;stats[2]+=len(inds)*size*size*len(a)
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
        Z=np.zeros(self.shape)
        Z.ravel()[self.addr]=self.values
        Z[:,:,b,a]=Z[:,:,a,b]
        G=self.G[:,None]
        T=tr(G)@Z@G
        B=np.ascontiguousarray(T[:,:,a,b]*self.scale)
        HH=B@tr(B)
        schur_add(H,self.rows,HH)
    def forward(self,r,h):
        self.put(sym(self.G@self.rr@tr(self.G)),r)
    def back(self,y,out):
        self.put(sym(tr(self.G)@self.unpack(out)@self.G),out)
class StreamIP:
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
            key0=n,round(4*np.log2(len(r)))
            nb=max(1,int(3.e6/(len(r)*n*n+len(r)**2)))
            key=key0[0],key0[1],int(a//max(nb*l,1)) if n>=12 else 0
            inds[key].append(np.arange(a,a+l));row[key].append(r);a+=l;raw+=len(r)*n*n
        assert a==A.shape[1]
        stats=np.zeros(3)
        self.groups=[Temporary(k[0],np.stack(ix),row[k],A,stats) for k,ix in inds.items()]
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
                tmp=A@r
                target=(rp-T@tmp)*d
                w=la.cho_solve(L,target)
                u=target-H@w
                if np.linalg.norm(u)>1.e-10*np.linalg.norm(target):w+=la.cho_solve(L,u)
                dy=d*w
                yb=T.T@dy;v=A.T@yb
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

compact.SparseIP=StreamIP
