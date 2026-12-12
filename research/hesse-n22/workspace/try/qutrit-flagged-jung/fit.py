"""Explore a localized angular inequality for the flagged problem."""
from probe import *
from scipy.optimize import linprog
import os,sys
kappa=2*(v/p)**2-1
rho=1-2*kappa
t0=1/np.sqrt(3);d0=np.sqrt(2/3)
smin=np.sqrt((1-kappa)/2)
smax=2*kappa/np.sqrt(2*(1-kappa))
beta=3*q/(p/np.sqrt(2)-q)
A=p*p+q*q-v*v
def defect(s,z,e,a,b):
    d=np.sqrt(np.maximum(0,(1-s)*(1+s)))
    m=s*d+d*z*a+s*z*e*b
    c=z*z*np.maximum(0,1-a*a-b*b)*(d*d+s*s*e*e)
    return p*p*d*d+q*q*s*s-v*v+A*e*e/(1-e*e)+q*q*(2*z*(s*a-e*d*b)+z*z*(1-e*e))+2*p*q*np.sqrt(m*m+c)
def boundary(z,e,a,b):
    s=np.full_like(z,smax)
    ok=defect(s,z,e,a,b)<=0
    z,e,a,b=(x[ok] for x in (z,e,a,b))
    l=np.full_like(z,smin);r=s[ok]
    for _ in range(46):
        m=(l+r)/2
        y=defect(m,z,e,a,b)>0
        l=np.where(y,m,l)
        r=np.where(y,r,m)
    return np.stack([r,z,e,a,b],axis=-1)
def samples(n=30000,seed=1):
    g=np.random.default_rng(seed)
    z=np.exp(g.uniform(-5,np.log(12),n))
    e=g.uniform(-.84,.84,n)*np.where(g.random(n)<.68,np.minimum(1,z),1)
    theta=g.uniform(0,2*np.pi,n)
    rad=np.where(g.random(n)<.62,1,np.sqrt(g.random(n)))
    a,b=rad*np.cos(theta),rad*np.sin(theta)
    z2=g.uniform(.001,2,n//2)
    a2=g.uniform(-1,1,len(z2))
    t=np.zeros(len(z2))
    u=np.ones(len(z2))
    rows=[boundary(z,e,a,b),boundary(z2,t,a2,t),boundary(z2,t,np.sign(a2),t),boundary(z2,t,t,np.sign(a2))]
    r=np.vstack(rows)
    extra=r[:n//4].copy()
    extra[:,0]+=g.random(len(extra))*(smax-extra[:,0])
    out=np.vstack([r,extra])
    special=[]
    for c in np.r_[np.linspace(.2,kappa,120),1/3+np.array([.0001,-.0001])]:
        if not (1-2*c*c>0):continue
        for sign in (-1,1):
            # One ray either parallel or antiparallel to the shift, others form a cone.
            # Within-cone pair as well as an edge from the pole.
            for f in (1.,.67,1.3):
                y=sign*-c;d=np.sqrt(1-y*y)
                for zz in (.001,.2,.6,1.,1.4):
                    z0=zz*(1+1/f)/2;e0=(1/f-1)/(1/f+1)
                    s=np.sqrt((1-c)/2);dd=np.sqrt(1-s*s)
                    if defect(s,z0,e0,sign*s,sign*dd)<1e-10:special.append([s,z0,e0,sign*s,sign*dd])
    return np.vstack([out,np.array(special)])
def params(R):
    s,z,e,a,b=R.T
    d=np.sqrt(1-s*s)
    c=2*s*s-1
    D=4*s*s*d*d*(1-a*a-b*b)
    u,w=s*a+d*b,s*a-d*b
    x,y=z*(1+e),z*(1-e)
    return c,D,x,y,u,w
def target(R,K=.2,shape=0):
    c,D,x,y,u,w=params(R)
    left,right=0,0
    def terms(x,u,w):
        t=x*u
        if shape==1:x=x/(1+x*x)**.5;t=x*u
        if shape==2:x=x/(1+x);t=x*u
        T=u*w-c*u*u
        V=1+3*c
        L=w-c*u
        G=rho*(1-c)*(1-u*u)-D
        H=w*w-c*u*u-kappa*(1-c)
        base=c+1/3-beta*x*L+K*(V*t+3*c*K*t*t)
        return np.stack([base,x*x*T,x*x*G,x*x*H],axis=-1)
    return (terms(x,u,w)+terms(y,w,u))/2
def scale(R):
    s,z,e,a,b=R.T
    return np.minimum(3,z*z+e*e+np.maximum(0,abs(s-t0)-.5*z))
def lp(R,K=.2,shape=0):
    rows=target(R,K,shape)/scale(R)[:,None]
    n=len(rows)
    ids=np.arange(0,n,80)
    for it in range(24):
        r=linprog([0,0,0,-1],np.c_[-rows[ids,1:],np.ones(len(ids))],rows[ids,0],bounds=[(None,None),(0,None),(0,None),(None,None)],method='highs')
        val=rows[:,0]+rows[:,1:]@r.x[:3]
        if val.min()>r.x[-1]-1e-8:break
        ids=np.unique(np.r_[ids,np.argpartition(val,14)[:14]])
    print(K,shape,r.x,'minimum',val.min(),R[val.argmin()],flush=True)
    return r.x
if __name__=='__main__':
    print(q,p,v,kappa,rho,smin,smax,beta,A)
    R=samples()
    print(len(R),np.max(defect(*R.T)))
    for k in [.05,.15,.2,.25,.3,.4]:
        for shape in range(3):lp(R,k,shape)
