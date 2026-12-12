from fix import *
from scipy.optimize import linprog
def features(r,a,k):
    n=len(r)
    x=abs(r@r.conj().T)**2
    b=(x*x)@a
    t=x[:,k]
    s=np.zeros((n,4*n));s[:,::4]=np.eye(n)
    Y=np.einsum("ndij,mji->nmd",pieces(r),P(r)).real
    i2k=np.zeros_like(s);k2i=np.zeros_like(s)
    for i in range(n):
        k2i[i,4*k:4*k+4]=Y[k,i]
        i2k[i,4*i:4*i+4]=Y[i,k]
    A=[]
    for arr in [s[k]-s,k2i-i2k]:
        for j in range(3):
            A.append((a*(t-.25)*t**j)@arr)
    for arr in [s[k]+s,k2i+i2k]:
        for j in range(3):
            A.append((a*(b-b[k])*t**j)@arr)
    return np.array(A)
def make(r,a,k):
    b=tiltcoef(r,a,k)
    M=features(r,a,k)
    return b,M
def B(r,a,k,w):
    b,M=make(r,a,k)
    return b+w@M

class Trial:
    def __init__(self,r,a,k,seed=True):
        self.r,self.a,self.k=r,a,k
        self.b,self.M=make(r,a,k)
        n=len(r)
        prob=Problem(r)
        t=pairs(n)
        t=t[np.any(t==k,axis=1)]
        prob.complete(r[t[:,2]],t[:,[2,0,1]])
        edge=r[t]
        ok=abs(np.sum(edge[:,0].conj()*edge[:,1],axis=1))<1-1.e-10
        axes=pairsplit(edge[ok])
        prob.phase(t[ok],*tilted(axes,flag))
        self.anchors=triples(n)
        self.anchors=self.anchors[np.any(self.anchors==k,axis=1)]
        x=r[self.anchors].transpose((0,2,1))
        u,s,w=np.linalg.svd(x)
        self.U=u@w
        prob.add(self.anchors,projectors(self.U))
        self.fresh=self.U
        self.binary=np.array([(i,j) for i in range(n) for j in range(n) if i!=j and (k==i or k==j)],int)
        H=P(r[self.binary[:,0]])
        prob.add(self.binary,np.stack([H,I-H],axis=1))
        self.prob=prob
        self.prev=1.
        self.saves=0
        self.seed=seed
        self.orig=prob.rows+[]
    def solve(self,w,steps=12,threshold=-.0002,tol=2.e-6):
        prob=self.prob
        offset=self.b+w@self.M
        for it in range(steps):
            shift(prob,offset)
            try:sol=prob.solve(tol/150)
            finally:shift(prob,-offset)
            raw=offset@sol[:-1]
            self.prev=sol[-1]
            if sol[-1]<threshold-1.e-8:return sol[-1],None
            C=np.einsum('ndij,nd->nij',prob.C,sol[:-1].reshape(-1,4))
            b=self.binary;i,j=b.T
            W=C[i]-C[j];val,V=np.linalg.eigh(W)
            loss=val[:,0]+np.trace(C[j],axis1=1,axis2=2).real
            ok=loss<sol[-1]+raw-tol
            if np.any(ok):
                R=P(V[ok,:,0])
                prob.add(b[ok],np.stack([R,I-R],axis=1))
            length=len(self.U)
            t=np.tile(self.anchors,(2,1))
            Y2,ff=jacobi(C,t,np.vstack([self.U,self.fresh]).copy())
            self.fresh=Y2[length:]
            ok2=ff<sol[-1]+raw-tol
            if ok2.any():prob.add(t[ok2],projectors(Y2[ok2]))
            if not ok.any() and not ok2.any():break
        least=min(ff.min(),loss.min(),sol[-1]+raw)
        return sol[-1],(least-self.b@sol[:-1],self.M@sol[:-1],sol)
def feed():
    for num,row in enumerate(flagsets()):
        name,r,a=row
        if num%3==0 and num<27:
            for k in [0,1,4,5]:yield name,k,r,a
        if name in ['split-0-0.2','split-0-0.5','split-4-0.2']:
            for k in [0,1,4,5]:yield name,k,r,a
    for row in list(testsets(n=35))[8:]:
        name,r,a=row
        for k in np.unique([np.argmax(a),np.argmin(a)]):yield name,int(k),r,a
def fit(dataset=None):
    if dataset is None:dataset=list(feed())
    T=[(name,k,Trial(r,a,k)) for name,k,r,a in dataset]
    prev=np.array([-.035,.06,0,0,0,0,0,.16,-.16,0,0,0])
    rows=[]
    for it in range(36):
        st=time.monotonic()
        worst=-10;who=None;ncuts=0
        for name,k,t in T:
            ub,info=t.solve(prev,steps=14 if it==0 else 6)
            if ub>worst:
                worst=ub;who=(name,k)
            if info is not None:
                z,m,sol=info
                rows.append((m,z))
                ncuts+=1
        print("it",it,"worst",worst,who,"cuts",ncuts,"time",round(time.monotonic()-st,3),flush=True)
        if worst<-.0002:break
        m,z=zip(*rows)
        a=np.array(m);r=len(prev)
        A=np.c_[-a,np.ones(len(a)),np.zeros_like(a)]
        M=np.c_[np.eye(r),np.zeros(r),-np.eye(r)]
        N=np.c_[-np.eye(r),np.zeros(r),-np.eye(r)]
        c=linprog(np.r_[np.zeros(r),-1,.0001*np.ones(r)],
                  A_ub=np.vstack([A,M,N]),b_ub=np.r_[-np.array(z),np.zeros(2*r)],
                  bounds=[(-.3,.3)]*r+[(-.5,.0006)]+[(0,.3)]*r,method='highs')
        prev=c.x[:r]
        print('pred',c.x[r],'coeff',prev.round(6),flush=True)
        np.save('fit.npy',prev)
    np.save('last.npy',prev)
    return prev
if __name__=='__main__':fit()
