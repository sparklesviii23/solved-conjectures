"""Numerical active-basis pair constraints for a universal threshold."""
from master import *
from cone import make
from polygon import polygon
def active(g,M,alpha=None,n=9):
    # Work in directed plane eigenvalues a,b.
    x=g.x;u=1-x
    s,t=g.s[g.i,None],g.s[g.j,None]
    v=g.v if alpha is None else 1-3*alpha
    al=(1-v)/3
    K=(1-2*al)*s-al*t;J=(1-2*al)*t-al*s
    D=np.sqrt(np.maximum(0,u*u*(K-J)**2+4*u*K*J))
    A=np.minimum(u*s,(u*(K-J)+D)/2)
    B=np.minimum(u*t,(u*(J-K)+D)/2)
    low=u*(s-t-K);high=u*(s-t+J);tot=v*np.sqrt(u)*(s+t)
    L=[(-u,0*x,0*x),(u,0*x,A),(0*x,-u,0*x),(0*x,u,B),(u,-u,high),(-u,u,-low),(u,u,tot)]
    # beta F + v u a^2 - 2 beta v (s-t) u a - beta^2 (s-t)^2 - v^2(s+2M) u a
    # F = a^2+b^2-2xab + (s-t-a+b)^2
    ell=[]
    for i in [0,1]:
        rs,rt=(s,t) if i==0 else (t,s)
        d=rs-rt
        h=2*al+v*u;k=2*al+0*x;f=-al*(1+x)
        aa=-al*d-al*v*d*u-.5*v*v*(rs+2*M)*u
        bb=al*d+0*x
        c=al*(1-al)*d*d+0*x
        if i==1:h,k,aa,bb=k,h,bb,aa
        det=h*k-f*f;det=np.where(u>1e-10,det,1.)
        yc=(f*bb-k*aa)/det;zc=(f*aa-h*bb)/det
        r2=-c-aa*yc-bb*zc
        ell.append((h,k,f,aa,bb,c))
        for theta in np.linspace(0,2*np.pi,n,endpoint=False):
            dx,dy=np.cos(theta),np.sin(theta)
            mx=dx*yc+dy*zc+np.sqrt(np.maximum(0,r2*(dx*dx*k+dy*dy*h-2*dx*dy*f)/det))
            L.append((dx*u,dy*u,u*mx))
    # Extra supports near the axes via gradients at zero and the cap points.
    for h,k,f,a,b,c in ell:
        for y,z in [(0,0),(s,t),(s,0),(0,t),(s/2,0),(0,t/2)]:
            p=h*y+f*z+a;q=f*y+k*z+b
            L.append((2*p*u,2*q*u,u*(h*y*y+k*z*z+2*f*y*z-c)))
    # vectorized clipping of polygons
    P=[(0*x,0*x),(s+0*x,0*x),(s+0*x,t+0*x),(0*x,t+0*x)]
    Y,Z=np.stack([a for a,_ in P],axis=-1),np.stack([b for _,b in P],axis=-1)
    Y=Y.reshape(-1,4);Z=Z.reshape(-1,4)
    cnt=np.full(len(Y),4);idx=np.arange(len(Y))
    for p,q,b in L:
        if np.isscalar(b):b=b+0*x
        if len(np.shape(p))==0:p=p+0*x
        if len(np.shape(q))==0:q=q+0*x
        w=p.reshape(-1,1)*Y+q.reshape(-1,1)*Z-b.reshape(-1,1)
        w=np.where(abs(w)<1e-12,0,w)
        j=np.arange(Y.shape[1])[None];prev=np.where(j>0,j-1,(cnt-1)[:,None])
        mask=j<cnt[:,None]
        h=(w<=0)&mask;wp=np.take_along_axis(w,prev,axis=1)
        cross=((wp>0)!=(w>0))&mask
        new=np.cumsum(h.astype(int)+cross,axis=1)
        cnt=new[:,-1];dim=max(1,cnt.max())
        a=np.zeros((len(cnt),dim));c=np.zeros_like(a)
        i,j=np.nonzero(cross)
        k=prev[i,j];l=new[i,j]-1-h[i,j]
        r=w[i,j]/(w[i,j]-wp[i,j])
        a[i,l]=Y[i,j]+r*(Y[i,k]-Y[i,j]);c[i,l]=Z[i,j]+r*(Z[i,k]-Z[i,j])
        i,j=np.nonzero(h)
        a[i,new[i,j]-1]=Y[i,j];c[i,new[i,j]-1]=Z[i,j]
        Y,Z=a,c
    for j in range(Y.shape[1]):
        Y[:,j]=np.where(j<cnt,Y[:,j],Y[:,0]);Z[:,j]=np.where(j<cnt,Z[:,j],Z[:,0])
    g.y=Y=Y.T.reshape(-1,*x.shape)*u/s
    g.z=Z=Z.T.reshape(-1,*x.shape)*u/t
    k=(s-t)/(s+t);d=1-np.sqrt(1-k*k)
    g.Q=(1-np.sqrt(u))*.5*(s*Y+t*Z)-x*.5*(k*(s*Y-t*Z)-d*np.sqrt(u)*(s*Y+t*Z))
    g.valid=cnt.reshape(x.shape)>0
    return g
def trial(v,lo,N,cycles=8,D=2,extra=2,rays=-1):
    t0=clock();R=1/((1-v)/3)-2
    M=float(os.getenv('TOP',lo*R))
    g=active(Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[lo*np.geomspace(1,M/lo,N+1),1]),lo=lo,v=v),M)
    a=Program(g,1,D,extra,count='NOCNT' not in os.environ)
    pool=[];rng=np.random.default_rng(42)
    for r in grid(rng,0):
        so,b=make(r,alpha=g.al)
        w=so.solve()
        if 'Solved' not in str(w.status):continue
        f=features(r,b,D,extra).sum(0)
        pool.append((so,f,w.x[:12]))
    a.addtrips([f@t for _,f,t in pool],[('init',i) for i in range(len(pool))])
    print('one type',v,lo,N,len(pool),g.n,len(g.i),flush=True)
    for it in range(cycles):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,_) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(F@r.x[:12]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
if __name__=='__main__':trial(float(sys.argv[1]),float(sys.argv[2]),*map(int,sys.argv[3:]))
