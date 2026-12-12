"""Linear moment tests for the three simultaneous amplitude constraints."""
from scan import *
from scipy.optimize import linprog
import os
T=9*q*q
t=T*(T-6)/4
eps=1-q*q
cut=(2*q*q-1)**2
def sigma(X):return X.mean(axis=1)
def basis(X,D,repeat=0,nu0=0,nu1=1/6,d=3,level=1):
    Y=np.roll(X,1,axis=1);Z=np.roll(X,2,axis=1)
    S=X.sum(axis=1);R=(D+S-1)/2;B2=X.prod(axis=1)
    H=X-.25
    A=(X*(1-X));U=(X-.25)*(1-X);V=(Y-.25)*(1-Y);W=(Z-.25)*(1-Z)
    nu=sigma(X**2)-1/6
    m3=2*R**2-B2-1/36
    n3=B2-1/24
    col=[sigma(X)-1/3]
    for i in range(d+1):
        col.append(sigma(H**i*(D[:,None]-(1-X)/3)))
        if i:col.append(sigma(H**i*(Y+Z-2/3)))
    if level>=1:
        col.append(repeat*(sigma(X)-5/9))
        # previous line only on exact double labels, including triples weighted by collision count
    nf=len(col)
    col.extend([nu, repeat-1/9])
    fm=max(1/3+nu0,.5-4/np.sqrt(30)*np.sqrt(nu1))
    fn=max(1/6+1.5*nu0,.25-6/np.sqrt(56)*np.sqrt(nu1))
    col.extend([m3-fm*nu,n3-fn*nu])
    if level>=1:
        col.extend([sigma(U*V),R*sigma(X*Y)-1/36-nu/3])
    if level>=2:
        # zonal covariance, conditioned on the ray shared by Y and Z
        for sign in (-2,-.5,0,.5,2):
            h=(Y-.25)*(1-Y)*(1+sign*(Y-.25))
            g=(Z-.25)*(1-Z)*(1+sign*(Z-.25))
            col.append(sigma(h*g))
        for sign in (-3,-1,0,1,3):
            h=(Y-.25)*(1+sign*(Y-.25))
            g=(Z-.25)*(1+sign*(Z-.25))
            col.append(sigma(h*g*(R[:,None]-Y*Z)))
            col.append(sigma(h*g*(X+Y*Z-2*R[:,None]-(1-Y)*(1-Z)*.5)))
    if level>=3:
        col.extend([(2/3)*nu-m3,(1/2)*nu-n3])
    return np.column_stack(col),nf
def population(x,y,z,D,r=0):
    X=np.column_stack(np.broadcast_arrays(x,y,z))
    return np.column_stack((X,np.broadcast_to(D,len(X)),np.broadcast_to(r,len(X))))
def polar(edges,m,scale=q):
    # nonnegative edge energies sum to one. r_i is energy opposite vertex i
    h=edges
    w=np.sqrt(1-h)
    wprod=w.prod(axis=1)
    f=1-scale**2
    v=scale;w1=np.roll(w,1,axis=1);w2=np.roll(w,2,axis=1)
    j=np.roll(h,1,axis=1);k=np.roll(h,2,axis=1)
    p=np.sqrt(h.prod(axis=1))
    X=(f*v*v*h*(w1+w2)**2+f*f*j*k+2*f**1.5*v*(w1+w2)*(p*m)[:,None])/(w1*w2)**2
    D=(v**3+(2*f**1.5*p*m-v*f*(w*h).sum(axis=1))/wprod)**2
    return np.column_stack((X,D,np.zeros(len(X))))
def sample(n,seed=123):
    rng=np.random.default_rng(seed)
    P=[]
    for a in [.2,1,10,100,1e4]:
        h=rng.dirichlet([a]*3,n)
        h=h[np.max(h,axis=1)<1-1e-10]
        m=rng.uniform(-1,1,len(h))
        for l in [m,-1,1]:
            P.append(polar(h,np.broadcast_to(l,len(h))))
    for group in range(3):
        X=rng.random((n,3))
        if group==1:X[:,0]=cut
        if group==2:X[:,1]=X[:,0];X[:,2]=0
        S=X.sum(axis=1);b=2*np.sqrt(X.prod(axis=1))
        lo=np.maximum(0,1-S-b);hi=1-S+b
        for D in [lo,hi]:
            idx=(hi>=lo)&(X.max(axis=1)>=cut-1e-6)
            P.append(np.column_stack((X[idx],D[idx],np.zeros(idx.sum()))))
        # any triple with t^2 <= T
        bound=(S-.75+t)**2/(4*T)
        for D in [lo,np.minimum(hi,bound)]:
            idx=(hi>=lo)&(bound>=lo)
            P.append(np.column_stack((X[idx],D[idx],np.zeros(idx.sum()))))
    x=np.linspace(0,1,1001)
    P.append(population(x,x,1.,0.,1/3))
    P.append(population(.25,.25,1.,0.,1/3))
    P.append(population(1.,1.,1.,0.,1.))
    return np.vstack(P)
def fit(P,d=3,level=1,nu0=0,nu1=1/6):
    B,nf=basis(P[:,:3],P[:,3],P[:,4],nu0,nu1,d,level)
    def row(x=.25,y=.25,z=.25,D=.375,r=0.):return basis(np.array([[x,y,z]]),np.array([D]),np.array([r]),nu0,nu1,d,level)[0][0]
    h=1e-6
    dD=(row(D=.375+h)-row(D=.375-h))/(2*h)
    dx=(row(x=.25+h)-row(x=.25-h))/(2*h)
    dr=(row(.25+h,.25+h,1.,0.,1/3)-row(.25-h,.25-h,1.,0.,1/3))/(2*h)
    A=np.array([row(),row(D=0.),row(.25,.25,1.,0.,1/3),row(1.,1.,1.,0.,1.),dD,dx+dD*t/(2*T),dr])
    b=np.array([0.,0.,0.,0.,1.,0.,0.])
    c=np.zeros(B.shape[1]);c[nf]=-1
    r=linprog(c,A_ub=B,b_ub=np.zeros(len(B)),A_eq=A,b_eq=b,bounds=[(-1000,1000)]*nf+[(-1000,1000)]+[(0,1000)]*(len(c)-nf-1),method='highs',options={'primal_feasibility_tolerance':1e-8})
    return r
if __name__=='__main__':
    P=sample(1500)
    print(P.shape)
    for l in (1,2,3):
        for a,b in [(0,1/6),(0,.003),(.003,.01),(.01,.02),(.02,.04),(.04,.08),(.08,1/6)]:
            r=fit(P,4,l,a,b)
            print(l,a,b,r.fun, (np.round(r.x,4) if r.success and a==0 else ''),flush=True)
