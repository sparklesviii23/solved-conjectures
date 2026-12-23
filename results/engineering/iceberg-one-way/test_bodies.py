"""Numerical test of Theorems 1-3 and formulas (7),(10),(12).  The bodies are given by the radial function r=1+eps*g.
Each cap is integrated in polar coordinates about its own axis.  This code does not use body.py."""
import json,sys,numpy as np
from numpy.polynomial import legendre as Lg
from scipy.optimize import brentq
from scipy.special import lpmv
C=json.load(open(sys.path[0]+'/coefs.json')); bad=0
def rep(ok,t):
    global bad; bad+=not ok; print('PASS' if ok else 'FAIL',t,flush=True)
t0=lambda rho:brentq(lambda t:(1-t)**2*(2+t)/4-rho,-1,1,xtol=1e-15)
P2=lambda n,t:Lg.legval(t,Lg.legder([0]*n+[1],2)); lam=lambda n,t:2*np.pi*(1-t*t)**2*P2(n,t)/((n-1)*n*(n+1)*(n+2))
def ev(co,X,w=None):
    """sum of w(n)*term at unit vectors X; lpmv has the factor (-1)^m, m even"""
    z=X[:,2]; ph=np.arctan2(X[:,1],X[:,0]); return sum(float(c)*(w(n) if w else 1)*lpmv(m,n,z)*np.cos(m*ph) for n,m,c in co)
def compile_(co,w=None):
    """radial perturbation as Re((x+iy)^m) q(z): list of (m, numpy polynomial coefficients)"""
    D={}
    for n,m,c in co:
        q=Lg.leg2poly(Lg.legder([0]*n+[1],m) if m else [0]*n+[1])*float(c)*(w(n) if w else 1); o=D.get(m,np.zeros(1)); k=max(len(o),len(q)); D[m]=np.pad(o,(0,k-len(o)))+np.pad(q,(0,k-len(q)))
    return D
def evp(D,x,y,z):
    u=(x+1j*y)**2; out=0; pw=1; k=0
    for m in range(0,max(D)+1,2):
        if m in D: out=out+np.polynomial.polynomial.polyval(z,D[m])*(pw.real if m else 1)
        pw=pw*u
    return out
NP,NM=48,28; xg,wg=np.polynomial.legendre.leggauss(NM); psi=(np.arange(NP)+.5)*2*np.pi/NP
def whole(rad):
    z,w=np.polynomial.legendre.leggauss(60); p=(np.arange(120)+.25)*2*np.pi/120; Z,P=np.meshgrid(z,p,indexing='ij'); s=np.sqrt(1-Z**2); o=np.stack([s*np.cos(P),s*np.sin(P),Z],-1).reshape(-1,3); W=np.repeat(w,120)*2*np.pi/120
    r=rad(*o.T); vol=(W*r**3).sum()/3; return vol,(W*r**4)@o/4/vol
def cap(rad,V,rho,chunk=250):
    """U and tangential part of B-G.  Polar coordinates about the direction v: for each azimuth psi the cap is mu*<mu<1, t/mu<r<rad,
    with mu* the root of rad*mu=t; Gauss nodes on (mu*,1), so there is no kink in the integrand."""
    if rho>.5: U,D=cap(rad,-V,1-rho,chunk); k=(1-rho)/rho; return k*U,-k*D
    vol,G=whole(rad); Us=[];Ds=[]
    for v in np.array_split(V,max(1,len(V)//chunk)):
        a=np.where(np.abs(v[:,2:])<.7,[[0,0,1.]],[[1.,0,0]]); e1=np.cross(v,a); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(v,e1); e=e1[:,None]*np.cos(psi)[None,:,None]+e2[:,None]*np.sin(psi)[None,:,None]
        om=lambda mu:mu[...,None]*v.reshape((len(v),)+(1,)*(mu.ndim-1)+(3,))+np.sqrt(np.maximum(1-mu**2,0))[...,None]*(e if mu.ndim==2 else e[:,:,None])
        R=lambda mu:rad(*np.moveaxis(om(mu),-1,0)); t=np.full(len(v),t0(rho)); mu=np.repeat(t[:,None],NP,1)
        for it in range(30):
            for _ in range(12):
                d=t[:,None]/R(mu)-mu; mu=np.minimum(mu+d,1-1e-12)
                if np.abs(d).max()<1e-15: break
            m=mu[...,None]+(1-mu[...,None])*(xg+1)/2; w=(1-mu[...,None])/2*wg*2*np.pi/NP; r=R(m); q=t[:,None,None]/m; f=(w*(r**3-q**3)).sum((1,2))/3-rho*vol
            S=(R(mu)**2*(1-mu**2)/2).sum(1)*2*np.pi/NP
            dt=f/S; 
            if np.abs(dt).max()<3e-15: break
            t=t+dt
        o=om(m); B=((w*(r**4-q**4))[...,None]*o).sum((1,2))/4/(rho*vol); d=B-G; u=(d*v).sum(1); Us.append(u); Ds.append(d-u[:,None]*v)
    return np.concatenate(Us),np.concatenate(Ds)
def fib(n): i=np.arange(n)+.5; z=1-2*i/n; p=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.c_[s*np.cos(p),s*np.sin(p),z]
def frame(T,P): s,c=np.sin(T),np.cos(T); return np.stack([s*np.cos(P),s*np.sin(P),c],-1),np.stack([c*np.cos(P),c*np.sin(P),-s],-1),np.stack([-np.sin(P),np.cos(P),0*P],-1)
def zeros(field,nt=60,np_=40,e=.01,depth=7):
    """field(V) = tangent vectors.  Quarter sphere 0<=phi<=pi/2 (both planes are symmetry planes).  A cell is resolved if the field,
    in the frame (e_theta,e_phi), turns by less than 1 rad along each edge; then it has no zero in the cell (seen at this resolution).
    returns unresolved cells, evaluations, min |field|/sin(theta), and the angles of the field at the two ends"""
    th=np.linspace(e,np.pi-e,nt+1); ph=np.linspace(0,np.pi/2,np_+1); val={}
    N=2**depth; hT=(np.pi-2*e)/nt/N; hP=np.pi/2/np_/N
    cells=[(i*N,j*N,N) for i in range(nt) for j in range(np_)]; lo=9; ends=set()
    while cells:
        new=sorted({q for i,j,n in cells for q in ((i,j),(i+n,j),(i,j+n),(i+n,j+n))}-val.keys())
        if new:
            q=np.array(new); T=e+q[:,0]*hT; Ph=q[:,1]*hP; v,et,ep=frame(T,Ph); D=field(v)/np.sin(T)[:,None]; z=(D*et).sum(1)+1j*(D*ep).sum(1); lo=min(lo,np.abs(z).min()); val.update(zip(new,z.tolist()))
        nxt=[]; un=0
        for i,j,n in cells:
            c=[val[i,j],val[i+n,j],val[i+n,j+n],val[i,j+n]]
            if max(abs(np.angle(c[k]/c[k-1])) for k in range(4))>1.:
                if n==1: un+=1
                else: h=n//2; nxt+=[(i,j,h),(i+h,j,h),(i,j+h,h),(i+h,j+h,h)]
        if un: return un,len(val),lo
        cells=nxt
    return 0,len(val),lo
names=dict(general=0,no4=4,no5=5,no6=6,no7=7)
which=sys.argv[1:] or ['mult','dens','blind','half','robust']
X=fib(400)
def body(rho,name,eps):
    t=t0(rho); D=compile_(C[name],lambda n:1/lam(n,t)); k=np.abs(evp(D,*fib(20000).T)).max(); return (lambda x,y,z:1+eps/k*evp(D,x,y,z)),k
def one_way(r,rho): return zeros(lambda v:cap(r,v,rho)[1])
def check(rho,name,eps,label,bad_expected=False):
    """distance between (U-U0)/eps and the first-order prediction f/(rho V0); search for zeros of the torque away from the poles"""
    r,k=body(rho,name,eps); X=fib(400); U,_=cap(r,X,rho); f=ev(C[name],X); u=(U-U.mean())/eps*k*rho*4*np.pi/3; err=np.abs(u-(f-f.mean())).max()/np.ptp(f); z,n,lo=one_way(r,rho)
    if bad_expected: rep(z>0,f'negative control, rho={rho:.5f} eps={eps:g} is too large: extra equilibria are found ({z} unresolved cells)'); return err
    rep(z==0,f'{label} rho={rho:.5f} {name} eps={eps:g}: no equilibrium except the two poles ({n} orientations, min torque arm/sin(theta) {lo:.1e}); distance from first order {err:.1e}'); return err
if 'mult' in which:
    x,w=np.polynomial.legendre.leggauss(400); e=0
    for n in range(2,18):
        for t in (-.8,-.3,0,.2,.6): s=(x*(1-t)+1+t)/2; e=max(e,abs(2*np.pi*(1-t)/2*(w*(s-t)*Lg.legval(s,[0]*n+[1])).sum()-lam(n,t)))
    rep(e<1e-12,f'(12) against quadrature of the Funk-Hecke integral, n=2..17: {e:.1e}')
if 'dens' in which:
    for rho,e in ((.05,1e-3),(.3,1e-4),(.89463,5e-4)): check(rho,'general',e,'ordinary density')
    a=check(.12,'general',2e-3,'',True); b=check(.12,'general',1e-3,'order test'); rep(1.6<a/b<2.4,f'the distance from first order halves with eps: ratio {a/b:.2f}')
if 'blind' in which:
    for name,n in (('no4',4),('no5',5),('no6',6),('no7',7)):
        tt=np.linspace(.01,.99,999); y=P2(n,tt); i=[j for j in range(998) if y[j]*y[j+1]<0]
        for q,j in enumerate(i):
            t=brentq(lambda s:P2(n,s),tt[j],tt[j+1],xtol=1e-15); rho=(1-t)**2*(2+t)/4; check(rho,name,{(4,0):1e-3,(5,0):3e-4,(6,0):3e-4,(6,1):3e-5,(7,0):1e-3,(7,1):1e-3}[n,q],f'blind density of degree {n},')
if 'half' in which:
    from body import Body
    B=Body([(2,0),(2,2),(3,0),(3,2),(4,2)]); co=np.array([.05,.04,.06,-.03,.02]); V=fib(80); a,b=B.floatU(co,V,.5)[1],B.floatU(co,-V,.5)[1]; rep(np.abs(a-b).max()<1e-12,f'Theorem 1, U(v)=U(-v) at rho=1/2 (surface integrals of body.py): difference {np.abs(a-b).max():.1e}, range of U {np.ptp(a):.1e}')
    a,b=B.floatU(co,V,.3)[1],B.floatU(co,-V,.3)[1]; rep(np.abs(a-b).max()>1e-4,f'negative control: at rho=0.3 the difference is {np.abs(a-b).max():.1e}')
    r,_=body(.4,'general',.02); V=fib(50)
    a,_=cap(r,V,.2); b,_=cap(r,-V,.8); rep(np.abs(.2*a-.8*b).max()<1e-10,f'(7) duality: {np.abs(.2*a-.8*b).max():.1e}')
if 'robust' in which:
    r,_=body(.05,'general',1e-3)
    for rho in (.0497,.0503): z,n,lo=one_way(r,rho); rep(z==0,f'Theorem 3, body designed for 0.05 at rho={rho}: only two equilibria ({n} orientations, min {lo:.1e})')
if __name__=='__main__': print('test_bodies:','ALL PASS' if not bad else f'{bad} FAIL'); sys.exit(bad>0)
