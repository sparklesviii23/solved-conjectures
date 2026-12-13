"""Quadratic upper bounds on the equal-price specialization of N and E."""
from refine import *
from marked import Extreme,det
from oracle import instance,ah
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
def lmo(y,eq=0,d=0.):
    # Analytic minimum of y dot c under sum trace 1 and repeated-label constraints
    t=y.reshape(3,4).copy()
    if eq>1:t[:]=t.mean(0)
    elif eq:t[1:]=t[1:].mean(0)
    v=t[:,0]-t[:,1]
    z=np.sqrt(v*v+t[:,2]*t[:,2]+t[:,3]*t[:,3])
    t[:,0]=v;t[:,1]=-v
    out=(np.array([1.,1.,0.,0.])-(1-2*d)*t/np.maximum(z,1.e-20)[:,None])/6
    if eq>1:out[:]=out.mean(0)
    elif eq:out[1:]=out[1:].mean(0)
    return out.flatten(),0.
def loss(q,c,d):
    a=np.einsum("ni,ijk->njk",c.reshape(3,4),P)
    return d*instance(False,1.e-9).eval(q@a@adj(q),np.ones(3))[0]
def separate(o,W,eq,d,start,it=5):
    x,h=start
    val=x@W@x-h
    for _ in range(it):
        y=2*W@x
        c,b=o.cut(y) if o else lmo(y,eq,d)
        v=c-x
        m=y@v-b+h
        if m>-2.e-8:break
        z=v@W@v
        u=min(-.5*m/z,1.)if z>0 else 1.
        x=x+u*v;h=h+u*(b-h)
        val=x@W@x-h
    return val,x,h
def lp(G,b,w,f,cap,reg):
    n=G.shape[1]
    # Penalize magnitude of all signed and angular coefficients
    M=np.c_[G[:,:f],-G[:,:f],G[:,f:],w]
    q=np.r_[np.full(n+f,reg),1.]
    try:
        sol=linprog(q,A_ub=-M,b_ub=-b,bounds=[(0.,cap)]*(n+f)+[(0.,.5)],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-8,'dual_feasibility_tolerance':1.e-10})
        if not sol.success:raise RuntimeError(sol.message)
    except RuntimeError:
        sol=linprog(q,A_ub=-M,b_ub=-b,bounds=[(0.,cap)]*(n+f)+[(0.,.5)],method='highs-ds')
    if not sol.success:raise RuntimeError(sol.message)
    x=sol.x
    return np.r_[x[:f]-x[f:2*f],x[2*f:-1]],x[-1],-sol.ineqlin.marginals
def init(R,w,d,seed):
    rng=np.random.default_rng(seed)
    Q=build(R)[1]
    O=[];X=[];B=[];J=[]
    for i,(r,q,t)in enumerate(zip(R,Q,w)):
        c=np.array([.5,.5,0.,0.]*3)/3
        b=loss(q,c,t)if t>1.e-12 else 0.
        O.append(Extreme(q,t,d,np.ones(3)/3)if t>1.e-12 else None)
        X.append(c);B.append(b);J.append(i)
        if O[-1]:
            for y in (np.zeros(12),rng.normal(size=12)*t*.12):
                a,h=O[-1].cut(y)
                X.append(a);B.append(h);J.append(i)
        else:
            for j in range(2):
                a,h=lmo(rng.normal(size=12),r[-1],d)
                X.append(a);B.append(h);J.append(i)
    return Q,O,np.array(X),np.array(B),np.array(J)
def augmented(R,C,opts):
    F,n,dims=packed(R,C,opts)
    pi,A,J=expand(R,C)
    sx=tr(A);r=np.mean(sx,axis=1)
    x=ct(shift(pi),shift(pi,-1))
    w=det(R)
    b2=2*ct(A,A)-sx*sx
    q=sx*sx
    # Terms that use the known common trace or the opposite pair
    cols=[r*r*(1/6-np.mean(x*x,1)),r*r*w*(.375-w),-r*r*np.mean((x-.25)**2*(1-J),1)]
    for h in [b2,q-b2]:
        for g in [1/6-x*x,1/9-J]:cols.append((h*g).mean(1))
    return np.c_[F,np.stack(cols,axis=1)],n,dims+[1]*len(cols)
def tg2(R,opts,b=6):
    i,j=np.triu_indices(12)
    W=np.eye(12)[i]+np.eye(12)[j]*(i!=j)[:,None]
    for k in range(0,len(R),b):
        S=R[k:k+b]
        F,n,dims=augmented(np.repeat(S,78,axis=0),np.tile(W,(len(S),1)),opts)
        F=F.reshape(len(S),78,-1)
        ix=np.where(i==j)[0]
        H=F[:,ix,:]
        p=(F-H[:,i,:]-H[:,j,:])*.5
        p[:,ix,:]=H
        yield p
def fit(tag,rounds=15,level=6,k=2,d=0.,degree=3,hn=4,full=0,seed=1487):
    t0=time.perf_counter()
    opts=(9,degree,hn,0,full)
    rng=np.random.default_rng(seed)
    R=shapecloud(seed,level)
    w=det(R)**k
    Q,O,X,b,J=init(R,w,d,seed)
    S=np.array(list(generate(9,1243))+list(special(5)))
    U=rng.normal(size=(len(S),3,4));U[:,:,1]=1.-U[:,:,0]
    F0,nf,dims=augmented(S,U.reshape(-1,12),opts)
    cols,free=shrink(F0,nf)
    cols=cols[:free]
    T=np.concatenate(list(tg2(R,opts)))
    G=np.concatenate([bil(T[J[i:i+160]],X[i:i+160])for i in range(0,len(J),160)])
    assert np.max(abs(augmented(R[J[:24]],X[:24],opts)[0]-G[:24]))<1.e-7
    directions=standard(dims,mode=0)
    cnt=len(directions)
    print(tag,'power',k,'floor',d,'opts',opts,'T',T.shape,'free',free,'seconds',round(time.perf_counter()-t0,1),flush=True)
    for it in range(rounds):
        if it%5==0 and it:
            directions=[p for j,p in enumerate(directions)if j<cnt or j+free>=len(z) or z[j+free]>1.e-6 or j>=len(directions)-16]
        W=G[:,nf:]
        F=np.c_[G[:,cols],conv(W,directions)]
        for inner in range(2):
            z,alpha,mu=lp(F,b,w[J],free,.3,2.e-6)
            bad=sorted(cuts(mu@W,dims,1.e-5),key=lambda a:-a[0])[:16]
            if not bad or inner:break
            extra=[(i,x)for y,i,x in bad]
            directions+=extra
            F=np.c_[F,conv(W,extra)]
        y=direct(z,cols,nf,G.shape[1],directions)
        assert np.max(abs(F@z-G@y))<1.e-6
        scores=mat(T,y)
        ii=np.arange(len(R))if it%5==0 or it+1==rounds else np.unique(np.r_[J[mu>1.e-7],rng.choice(len(R),min(25,len(R)),replace=False)])
        more=[];worst=1.
        val=G@y+alpha*w[J]-b
        for i in ii:
            ids=np.flatnonzero(J==i)
            j=ids[val[ids].argmin()]
            v,c,h=separate(O[i],scores[i],R[i,-1],d,(X[j],b[j]),5)
            v+=w[i]*alpha
            worst=min(v,worst)
            if v < -2.e-7:more.append((i,c,h))
        print(it,'V',round(1-3*alpha,9),'target',round(1-3*ah,9),'worst',round(float(worst),9),'new',len(more),'rows',len(G),'dirs',len(directions),'time',round(time.perf_counter()-t0,1),flush=True)
        if it%3==0 or it+1==rounds or not more:
            np.savez_compressed(tag,R=R,J=J,X=X,b=b,mu=mu,z=y,alpha=alpha,opts=opts,d=d,k=k,w=w)
        directions+=[(i,x)for y,i,x in bad]
        if not more:
            if len(ii)==len(R)and not bad:break
            continue
        ids,c,h=map(np.array,zip(*more))
        fresh=np.concatenate([bil(T[ids[j:j+160]],c[j:j+160])for j in range(0,len(c),160)])
        # Keep the cheapest cut per geometry plus all active and recent cuts.
        keep=np.unique(np.r_[np.flatnonzero(mu>5.e-9),np.arange(max(0,len(G)-230),len(G)),[np.flatnonzero(J==i)[np.argmin(val[J==i])]for i in range(len(R))]])
        G=np.r_[G[keep],fresh];J=np.r_[J[keep],ids];X=np.r_[X[keep],c];b=np.r_[b[keep],h]
if __name__=="__main__":
    fit(sys.argv[1],*[f(x) for f,x in zip([int,int,float,float,int,int,int,int],sys.argv[2:])])
