from uniform import *
C=np.cos(np.pi/9);T=4+4*C;D0=.375
m=1/(T-2);a=T*(T-6)*m/3
def generate(N,seed):
    from scipy.stats import qmc
    x=qmc.Sobol(4,seed=seed).random_base2(N)
    p=x[:,:3].copy();w=x[:,3]
    S=p.sum(axis=1)-.75
    q=p-.5
    k=len(w)//10
    p[:k]*=.5
    p[k:2*k]=.25+.06*q[k:2*k]
    p[2*k:3*k,1]=p[2*k:3*k,2]
    p[3*k:4*k,1:]=0
    p[4*k:5*k,0]=0
    p[5*k:6*k]=.25+.025*q[5*k:6*k]
    p[6*k:7*k,1:]=p[6*k:7*k,:1]
    p[7*k:8*k,0:2]*=.06
    p[8*k:9*k,0:2]=.25+.06*q[8*k:9*k,:2]
    p=np.sort(p,axis=1)
    h=1-p.sum(axis=1);z=2*np.sqrt(p.prod(axis=1))
    w[::5]=0;w[1::5]=1
    d,w0=np.maximum(h-z,0),h+z
    D=d+w*(w0-d)
    D[k:2*k]=.375+.1*(w[k:2*k]-.5)
    D[5*k:6*k]=.375+.02*(w[5*k:6*k]-.5)
    keep=(D<=w0+1.e-10)&(D>=d-1.e-10)
    geo=np.column_stack([p,D])[keep]
    Q=np.array([[.25,.25,.25,v] for v in np.linspace(0,.5,41)])
    Z=np.array([[t,t,1.,0.] for t in np.linspace(0,1,51)])
    U=np.array([[0.,0.,t,1.-t] for t in np.linspace(0,1,151)])
    return np.vstack([geo,Q,Z,U])
def rays(G):
    x,y,z,d=G.T
    t=2*np.sqrt(x*y*z);R=d+x+y+z-1
    c=np.clip(R/np.where(t>1.e-12,t,1),-1,1)
    gram=np.tile(I,(len(x),1,1))
    gram[:,0,1]=np.sqrt(x);gram[:,0,2]=np.sqrt(y)
    gram[:,1,2]=np.sqrt(z)*(c+1j*np.sqrt(1-c*c))
    gram[:,1,0]=gram[:,0,1];gram[:,2,0]=gram[:,0,2];gram[:,2,1]=gram[:,1,2].conj()
    lam,E=np.linalg.eigh(gram)
    return E*np.sqrt(np.maximum(lam,0))[:,None,:]
def proj(z):
    z=z-(z.sum(axis=1,keepdims=True)-1)/3
    a=z.min(axis=1,keepdims=True)
    t=np.where(a<0,np.maximum(z+a*.5,0),z)
    return t/t.sum(axis=1,keepdims=True)
def targets(G,it=95,eps=1.e-10):
    D=G[:,-1];ok=D>eps
    out=np.zeros(len(G));B=rays(G[ok])
    best=np.ones(len(B));opt=np.full((len(B),3),1/3)
    v=opt.copy();t=1.;a1=v.copy();lower=np.zeros(len(v))
    for k in range(it):
        Z,s,W=np.linalg.svd(v[:,:,None]*B)
        g=np.einsum('tij,tij->ti',(Z@W).conj(),B).real
        val=s.sum(axis=1)
        use=val<best
        best[use]=val[use];opt[use]=v[use]
        lower=np.maximum(lower,g.min(axis=1))
        x=proj(v-.26*g)
        u=(1+np.sqrt(1+4*t*t))/2
        y=x+(t-1)/u*(x-a1)
        v=np.where((y.min(axis=1)<0)[:,None],x,y)
        t=u;a1=x
        if k%30==29:t=1;v=opt.copy()
    Tval=D[ok]**2*(9*best**2-T)
    out[ok]=Tval
    return out, np.max(D[ok]**2*(best-lower))
if __name__=="__main__":
    N,seed=int(sys.argv[1]),int(sys.argv[2])
    G=generate(N,seed)
    t=time.perf_counter()
    val,gap=targets(G)
    print("sample",G.shape,'value range',min(val),max(val),'dual spread',gap,'time',time.perf_counter()-t)
    np.savez(sys.argv[3]+'.npz',G=G,val=val)
