"""Trace-normalized sum at fixed price ratios. Tests affine dependence on cost directions."""
from marked import *
def vector(H):
    return np.stack([H[...,0,0].real,H[...,1,1].real,2*H[...,0,1].real,2*H[...,0,1].imag],axis=-1)
def fixed(R,prices,args):
    N,n,hn,lev,cards=args
    P0,Q0,C=variables(R)
    g=prices[:,:,None]
    X,f=features(R,*args)
    raw=X.reshape(len(R),-1,3,4)
    d=det(R)
    x=P0[0];y=Q0[0]
    z=np.roll(x,-1,axis=1)
    J=P0[-1]
    nu=(x*x).mean(1)-1/6
    cols=[-nu,1/9-J.mean(1),-d*(d-3/8),-((x-.25)**2*(1-J)).mean(1)]
    # Only use positive kernels on the marked cost. C_i = A_i / tr A_i has trace one.
    vec=np.stack(cols,axis=1)[:,:,None,None]*np.array([1.,1.,0.,0.])[None,None,None,:]
    arr=np.concatenate([raw,np.repeat(vec,3,axis=2)],axis=1)
    arr=arr/(3*prices[:,None,:,None])
    return arr.reshape((len(R),-1,12)),f
def model(R,prices,args,k,d):
    g,Q=build(R)
    w=det(R)**k
    X,f=fixed(R,prices,args)
    B=[Extreme(q,t,d,p)if t>1.e-14 else None for q,t,p in zip(Q,w,prices)]
    A=(prices[:,:,None]*np.array([.5,.5,0.,0.])).reshape(-1,12)
    b=w*np.array([instance(False,1.e-9).eval(q@adj(q)/2,p)[0] if y>1.e-14 else 0 for q,y,p in zip(Q,w,prices)])
    return X,f,B,w,A,b
def fit(tag,count=20,n=3,hn=4,lev=0,card=1,batch=7,k=2,d=0.,seed=2412):
    start=time.perf_counter()
    args=(9,n,hn,lev,card)
    R=np.array(list(special(10))+list(generate(batch,seed)))
    prices=np.ones((len(R),3))/3
    X,f,B,w,A,b=model(R,prices,args,k,d)
    J=np.arange(len(R));G=np.einsum('mki,mi->mk',X,A)
    print(tag,len(R),len(G[0]),f,args,k,d,flush=True)
    for it in range(count):
        c,alpha,mu=lp(G,b,w[J],f,.2,1.e-6)
        val,a,loss=sep(X,B,w,c,d,prices)
        v=val+w*alpha
        l=np.where(v<-5.e-8)[0]
        print(it,len(G),np.count_nonzero(mu>1.e-6),round(alpha,10),round(1-3*alpha,9),len(l),round(v.min(),9),'t',round(time.perf_counter()-start,2),flush=True)
        if it%3==0 or len(l)==0 or it+1==count:
            np.savez_compressed(tag,R=R,J=J,A=A,b=b,w=w,mu=mu,c=c,alpha=alpha,args=args,k=k,d=d,slack=v)
        if not len(l):break
        G0=np.einsum('mki,mi->mk',X,a)
        G=np.r_[G,G0[l]];b=np.r_[b,loss[l]];J=np.r_[J,l];A=np.r_[A,a[l]]
if __name__=='__main__':
    fit(sys.argv[1],*[f(x) for f,x in zip([int]*6+[float,float,int],sys.argv[2:])])
