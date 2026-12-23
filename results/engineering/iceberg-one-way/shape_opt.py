"""Largest one-way righting arm for a convex body.  The body is {x : |x| u(x/|x|) <= 1} with the gauge function u = 1 + sum c[n,m] Y[n,m],
Y = Pn^m(z) cos(m phi) scaled to maximum 1.  The body is convex if and only if Hess u + u >= 0 on the sphere (linear in c).
Maximise m with |tangential part of B-G| >= m*sin(theta)*R for all orientations on a grid and for all densities in a list,
by linear programs with a trust region and the exact first variation.  Caps are integrated without kinks (polar coordinates about v).
usage: shape_opt.py rho1[,rho2,..] Dmax seconds out.json [start.json]      densities below 1/2"""
import sys,os,json,time,numpy as np
import multiprocessing as mp
from scipy.optimize import linprog,brentq
from scipy.special import lpmv
from numpy.polynomial import legendre as Lg
def dirs(th,ph): S=np.sin(th); return np.stack([S*np.cos(ph),S*np.sin(ph),np.cos(th)],-1)
class Gauge:
    def __init__(s,nm,NP=32,NM=16):
        s.nm=nm; s.sc=[1/np.abs(lpmv(m,n,np.linspace(-1,1,4001))).max() for n,m in nm]; s.q=[Lg.leg2poly(Lg.legder([0]*n+[1],m) if m else [0]*n+[1])*k for (n,m),k in zip(nm,s.sc)]
        s.x,s.w=np.polynomial.legendre.leggauss(NM); s.psi=(np.arange(NP)+.5)*2*np.pi/NP; s.NP=NP
        z,w=np.polynomial.legendre.leggauss(48); p=(np.arange(64)+.5)*2*np.pi/64; Z,P=np.meshgrid(z,p,indexing='ij'); s.O=dirs(np.arccos(Z),P).reshape(-1,3); s.WO=np.repeat(w,64)*2*np.pi/64; s.YO=s.Y(s.O)
    def Y(s,o):
        z=o[...,2]; u=(o[...,0]+1j*o[...,1])**2; pw={0:np.ones_like(z)}; k=1+0j
        for m in range(2,max(m for _,m in s.nm)+1,2): k=k*u; pw[m]=k.real
        return np.stack([np.polynomial.polynomial.polyval(z,q)*pw[m] for (n,m),q in zip(s.nm,s.q)],-1)
    def val(s,c,o):
        z=o[...,2]; u=(o[...,0]+1j*o[...,1])**2; k=1+0j; out=1.
        for m in range(0,max(m for _,m in s.nm)+1,2):
            q=np.zeros(max(n for n,_ in s.nm)+1)
            for (n,mm),p,cc in zip(s.nm,s.q,c):
                if mm==m: q[:len(p)]+=p*cc
            out=out+np.polynomial.polynomial.polyval(z,q)*(k.real if m else 1); k=k*u
        return out
    def whole(s,c):
        r=1/(1+s.YO@c); vol=(s.WO*r**3).sum()/3; M=(s.WO*r**4)@s.O/4; dr=-(r*r)[:,None]*s.YO; dV=(s.WO*r*r)@dr; dM=((s.WO*r**3)[:,None]*s.O).T@dr; return vol,M/vol,dV,dM
    def arm(s,c,v,et,ep,rho,jac=False,t0=None):
        """tangential arm in the frame (et,ep) divided by R, and its derivative"""
        vol,G,dV,dM=s.whole(c); R=(3*vol/4/np.pi)**(1/3); e=et[:,None]*np.cos(s.psi)[None,:,None]+ep[:,None]*np.sin(s.psi)[None,:,None]; t=np.full(len(v),.6 if t0 is None else t0); mu=np.repeat(t[:,None],s.NP,1); W=2*np.pi/s.NP
        for it in range(30):
            for _ in range(15):
                o=mu[...,None]*v[:,None]+np.sqrt(1-mu**2)[...,None]*e; d=t[:,None]*s.val(c,o)-mu; mu=np.clip(mu+d,1e-6,1-1e-9)
                if np.abs(d).max()<1e-13: break
            m=mu[...,None]+(1-mu[...,None])*(s.x+1)/2; w=(1-mu[...,None])/2*s.w*W; o=m[...,None]*v[:,None,None]+np.sqrt(1-m*m)[...,None]*e[:,:,None]; r=1/s.val(c,o); q=t[:,None,None]/m
            rs=t[:,None]*np.sqrt(1/mu**2-1); S=(rs**2).sum(1)/2*W; dt=((w*(r**3-q**3)).sum((1,2))/3-rho*vol)/S
            if np.abs(dt).max()<1e-13: break
            t=t+dt
        B=((w*(r**4-q**4))[...,None]*o).sum((1,2))/4/(rho*vol); D=B-G; Q=np.stack([(D*et).sum(1),(D*ep).sum(1)],1)
        if not jac: return Q/R,t
        Y=s.Y(o); g=-(w*r**4)[...,None]*Y; ca=g.sum((1,2)); xs=(rs**3)[...,None]*e; xs=xs.sum(1)/3*W/S[:,None]; K=[]
        for k,ee in enumerate((et,ep)):
            xw=r*np.einsum('ipqj,ij->ipq',o,ee); ww=(xs*ee).sum(1)[:,None]; K.append((np.einsum('ipqk,ipq->ik',g,xw)-ww*ca+rho*ww*dV-rho*(ee@dM))/(rho*vol)-Q[:,k,None]*(4/3)*dV/vol)
        return Q/R,t,np.stack(K,1)/R
    def hess(s,T,P):
        """rows (3,pts,coef): Hess+1 in the frame (e_theta,e_phi): tt, pp, tp"""
        z,S=np.cos(T),np.sin(T); L=[]
        for (n,m),k in zip(s.nm,s.sc):
            q=lpmv(m,n,z)*k; q1=lpmv(m,n-1,z)*k if n-1>=m else 0*z; d=(n*z*q-(n+m)*q1)/S; dd=-z/S*d-(n*(n+1)-m*m/S**2)*q; C,si=np.cos(m*P),np.sin(m*P); L.append([(dd+q)*C,(z/S*d-m*m*q/S**2+q)*C,(-m*d+m*z/S*q)*si/S])
        return np.array(L).transpose(1,2,0)
if __name__=='__main__':
    pool=mp.get_context('fork').Pool(int(os.environ.get('NPROC','4')))
    rhos=[float(x) for x in sys.argv[1].split(',')]; D,Tm,out=int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; kap=.04; T0=time.time()
    C=json.load(open(sys.path[0]+'/coefs.json'))['general']; nm=[(n,m) for n in range(2,D+1) for m in range(0,n+1,2)]; b=Gauge(nm); c=np.zeros(len(nm)); r0=rhos[len(rhos)//2]
    if len(sys.argv)>5 and sys.argv[5]!='test':
        d=json.load(open(sys.argv[5]))
        for q,x in zip(d['nm'],d['c']):
            if tuple(q) in nm: c[nm.index(tuple(q))]=x
    else:
        t0=brentq(lambda t:(1-t)**2*(2+t)/4-r0,-1,1); lam=lambda n:2*np.pi*(1-t0*t0)**2*Lg.legval(t0,Lg.legder([0]*n+[1],2))/((n-1)*n*(n+1)*(n+2))
        for n,m,x in C: i=nm.index((n,m)); c[i]=-float(x)/lam(n)/b.sc[i]
        c*=(float(sys.argv[6]) if len(sys.argv)>6 else 1e-4)/np.abs(c).max()
    nt,np_=72,40; th=np.linspace(.03,np.pi-.03,nt); ph=np.linspace(0,np.pi/2,np_); Tt,Pp=[a.ravel() for a in np.meshgrid(th,ph,indexing='ij')]; V=dirs(Tt,Pp); S=np.sin(Tt); et=np.c_[np.cos(Tt)*np.cos(Pp),np.cos(Tt)*np.sin(Pp),-S]; ep=np.c_[-np.sin(Pp),np.cos(Pp),0*Pp]
    Tc,Pc=[a.ravel() for a in np.meshgrid(np.linspace(.01,np.pi-.01,60),np.linspace(0,np.pi/2,30),indexing='ij')]; H=b.hess(Tc,Pc); al=np.arange(8)*np.pi/8; RR=np.concatenate([H[0]*np.cos(a)**2+H[1]*np.sin(a)**2+2*H[2]*np.cos(a)*np.sin(a) for a in al])
    def curv(c): a=1+H[0]@c; d=1+H[1]@c; e=H[2]@c; return ((a+d)/2-np.sqrt((a-d)**2/4+e*e)).min()
    def f(c,jac=False):
        r=pool.starmap(b.arm,[(c,V[I],et[I],ep[I],rho,jac) for rho in rhos for I in np.array_split(np.arange(len(V)),16)]); F=[q[0] for q in r]; J=[q[2] for q in r] if jac else []
        return (np.concatenate(F),np.concatenate(J)) if jac else np.concatenate(F)
    n0=len(V)
    def add_points(F):
        """new directions at the centres and edge centres of the grid cells where the arm turns fast; the first n0 directions are the grid"""
        global V,S,et,ep
        N=len(V); T=set()
        for k in range(len(rhos)):
            z=(F[k*N:k*N+n0,0]+1j*F[k*N:k*N+n0,1]).reshape(nt,np_); a=np.abs(np.angle(z[1:]/z[:-1]))>.9; q=np.abs(np.angle(z[:,1:]/z[:,:-1]))>.9
            for i,j in zip(*np.nonzero(a)): T|={(2*i+1,2*j),(2*i+1,min(2*j+1,2*np_-2)),(2*i+1,max(2*j-1,0))}
            for i,j in zip(*np.nonzero(q)): T|={(2*i,2*j+1),(min(2*i+1,2*nt-2),2*j+1),(max(2*i-1,0),2*j+1)}
        T=sorted(T-seen)
        if not T: return False
        seen.update(T); T=np.array(T); t=.03+T[:,0]*(np.pi-.06)/(nt-1)/2; p=T[:,1]*np.pi/4/(np_-1); V=np.r_[V,dirs(t,p)]; S=np.r_[S,np.sin(t)]; et=np.r_[et,np.c_[np.cos(t)*np.cos(p),np.cos(t)*np.sin(p),-np.sin(t)]]; ep=np.r_[ep,np.c_[-np.sin(p),np.cos(p),0*p]]; return True
    seen=set()
    def grid(F): N=len(V); return np.stack([F[k*N:k*N+n0,0]+1j*F[k*N:k*N+n0,1] for k in range(len(rhos))]).reshape(len(rhos),nt,np_)
    def winding(F): z=grid(F); a=np.angle(z[:,1:]/z[:,:-1]); q=np.angle(z[:,:,1:]/z[:,:,:-1]); return int((np.abs(a[:,:,1:]-a[:,:,:-1]-q[:,1:]+q[:,:-1])>1).sum())
    def turn(F): z=grid(F); return max(np.abs(np.angle(z[:,1:]/z[:,:-1])).max(),np.abs(np.angle(z[:,:,1:]/z[:,:,:-1])).max())
    F,J=f(c,True)
    if add_points(F): F,J=f(c,True)
    n=np.hypot(*F.T); SS=np.tile(S,len(rhos)); m=(n/SS).min()
    if 'test' in sys.argv:
        for k in (0,5,len(c)-1): h=1e-5; e=np.eye(len(c))[k]; print('derivative test',nm[k],np.abs((f(c+h*e)-f(c-h*e))/(2*h)-J[:,:,k]).max(),np.abs(J[:,:,k]).max())
        print('start m %.2e turn %.2f winding %d directions %d time %.1f'%(m,turn(F),winding(F),len(V),time.time()-T0)); sys.exit()
    tr=np.abs(c).max()/3; it=0
    while time.time()-T0<Tm and tr>1e-7:
        it+=1; E=F/np.hypot(*F.T)[:,None]; A=np.einsum('ij,ijk->ik',E,J); a0=(E*F).sum(1); ok=False; sc=max(m,1e-7)
        while tr>1e-7 and time.time()-T0<Tm:
            use=a0-np.abs(A).sum(1)*tr<4*m*SS; uc=1+RR@c-np.abs(RR).sum(1)*tr<kap*1.05
            r=linprog(np.r_[np.zeros(len(c)),-1],A_ub=np.block([[-A[use]*tr/sc,SS[use][:,None]],[-RR[uc]*tr,np.zeros((uc.sum(),1))]]),b_ub=np.r_[a0[use]/sc,1+RR[uc]@c-kap*1.05],bounds=[(-1,1)]*len(c)+[(None,None)],method='highs')
            if r.x is None: tr/=3; continue
            c2=c+r.x[:-1]*tr; F2,J2=f(c2,True); n2=np.hypot(*F2.T); m2=(n2/SS).min()
            if m2>m*(1+1e-5) and ((F2*E).sum(1)>0).all() and curv(c2)>kap*.8 and winding(F2)==0: ok=True; break
            tr/=2.5
        if not ok: break
        c,F,J,m=c2,F2,J2,m2; tr=min(tr*2,.04); json.dump(dict(kind='gauge',rho=r0,rhos=rhos,nm=nm,c=c.tolist(),m=m,arm_max=float(n2.max()),curv=float(curv(c)),iterations=it),open(out,'w'))
        if len(V)<3*n0 and add_points(F): F,J=f(c,True); SS=np.tile(S,len(rhos)); m=(np.hypot(*F.T)/SS).min()
    print('rho',rhos,'D',D,'it',it,'dirs',len(V),'m %.4e max arm %.4e curv %.3f turn %.2f max|c| %.3f t=%.0fs'%(m,np.hypot(*F.T).max(),curv(c),turn(F),np.abs(c).max(),time.time()-T0),flush=True)
