"""Draws fig_body.png (stable and unstable position, water line) and fig_energy.png (energy of all orientations, equal-area map). Needs numpy only.
usage: figures.py shape.json"""
import sys,json,zlib,struct,numpy as np
args=sys.argv[1:]; sys.argv=[sys.argv[0],'none']
import test_bodies as T
from shape_opt import Gauge
def png(fn,a):
    a=np.clip(a*255+.5,0,255).astype(np.uint8); h,w,_=a.shape; raw=b''.join(b'\0'+a[i].tobytes() for i in range(h)); ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)); open(fn,'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw,9))+ch(b'IEND',b''))
d=json.load(open(args[0])); c=np.array(d['c']); g=Gauge([tuple(q) for q in d['nm']]); u=lambda X:np.linalg.norm(X,axis=-1)*g.val(c,X/np.maximum(np.linalg.norm(X,axis=-1),1e-9)[...,None]); rad=lambda x,y,z:1/g.val(c,np.stack([x,y,z],-1))
rho=1-d['rho']; vol,_=T.whole(rad); R=(3*vol/4/np.pi)**(1/3)
z=np.array([[0,0,1.],[0,0,-1.]]); U=T.cap(rad,z,rho)[0]; down=z[U.argmin()]; print('stable: body axis',down,'down; U/R at the two poles',U/R)
def view(v,az,n=420,ss=2):
    """orthographic view, v is down on the page; az = azimuth of the viewer"""
    N=n*ss; up=-v; f=np.array([np.cos(az),np.sin(az),0.]); r=np.cross(up,f); t=T.t0(1-rho); lo,hi=-1.3,1.3
    # water level: find the plane x.v=t with cap volume rho
    tt=np.linspace(-1.1,1.1,2); from_=lambda s:s
    a,b=-1.2,1.2; O,W=g.O,g.WO; rr=1/(1+g.YO@c)
    P=np.random.default_rng(0).normal(size=(400000,3)); P/=np.linalg.norm(P,axis=1)[:,None]; Q=P*(np.random.default_rng(1).random(400000)**(1/3)*rad(*P.T))[:,None]; w=np.repeat(1.,400000)*rad(*P.T)**3; s=Q@v; i=np.argsort(-s); lev=s[i][np.searchsorted(np.cumsum(w[i]),rho*w.sum())]
    y,x=np.meshgrid(np.linspace(hi,lo,N),np.linspace(lo,hi,N),indexing='ij'); base=x[...,None]*r+y[...,None]*up; A=np.zeros_like(x); 
    far=np.full_like(x,1.4); near=np.full_like(x,0.); inside=np.zeros(x.shape,bool); best=np.full_like(x,9.); bs=np.zeros_like(x)
    for q in np.linspace(-1.2,1.2,25): h=u(base+q*f); m=h<best; best=np.where(m,h,best); bs=np.where(m,q,bs)
    inside=best<=1; a=bs.copy(); b=np.full_like(x,1.5)
    for _ in range(30): m=(a+b)/2; k=u(base+m[...,None]*f)<=1; a=np.where(k,m,a); b=np.where(k,b,m)
    X=base+a[...,None]*f; e=1e-4; G=np.stack([u(X+e*np.eye(3)[i])-u(X-e*np.eye(3)[i]) for i in range(3)],-1); G/=np.linalg.norm(G,axis=-1)[...,None]; L=.5*f+.62*up+.6*r; L/=np.linalg.norm(L); sh=np.clip(G@L,0,1); hl=np.clip(G@((L+f)/np.linalg.norm(L+f)),0,1)**40
    img=np.ones(x.shape+(3,))*np.array([.965,.975,.985]); wl=-lev; sea=y<wl; img[sea]=np.array([.62,.78,.88])-((wl-y[sea])*.10)[:,None]
    col=np.array([.93,.97,1.])*(.5+.5*sh[...,None])+.25*hl[...,None]; uw=col*np.array([.55,.78,.93]); body=np.where((X@v>lev)[...,None],uw,col); img=np.where(inside[...,None],body,img); line=np.abs(y-wl)<.004; img[line&~inside]=[.15,.35,.5]; img=np.where((inside&(np.abs(X@v-lev)<.006))[...,None],np.array([.1,.3,.45]),img)
    return img.reshape(n,ss,n,ss,3).mean((1,3))
png('fig_body.png',np.concatenate([np.concatenate([view(down,a),np.ones((420,8,3)),view(-down,a)],1) for a in (.35,1.2)],0))
# energy map, Lambert azimuthal equal-area about the stable position
n=520; y,x=np.meshgrid(np.linspace(2,-2,n),np.linspace(-2,2,n),indexing='ij'); q=np.hypot(x,y); ok=q<1.999; th=2*np.arcsin(np.minimum(q/2,.9999)); ph=np.arctan2(y,x); s=down[2]
V=np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),s*np.cos(th)],-1)[ok]; k=np.r_[[0],np.arange(len(V))][1:]
# evaluate on a grid and interpolate
from scipy.interpolate import RectBivariateSpline
a=np.linspace(0,np.pi,91); b=np.linspace(0,2*np.pi,121); A,B=np.meshgrid(a,b,indexing='ij'); UU=T.cap(rad,np.stack([np.sin(A)*np.cos(B),np.sin(A)*np.sin(B),s*np.cos(A)],-1).reshape(-1,3),rho)[0].reshape(A.shape)/R; Ui=RectBivariateSpline(a,b,UU).ev(th[ok],ph[ok]%(2*np.pi)); lo,hi=UU.min(),UU.max(); w=(Ui-lo)/(hi-lo); print('energy range (max-min)/R =',hi-lo)
stops=np.array([[.03,.19,.38],[.13,.44,.71],[.42,.68,.84],[.78,.86,.94],[.97,.98,1.]]); f=w*4; i=np.minimum(f.astype(int),3); C=stops[i]+(stops[i+1]-stops[i])*(f-i)[:,None]
W=np.full(x.shape,np.nan); W[ok]=w*20; F=np.floor(W); ed=np.zeros(x.shape,bool); ed[:,1:]|=F[:,1:]!=F[:,:-1]; ed[1:]|=F[1:]!=F[:-1]
img=np.ones(x.shape+(3,)); img[ok]=C; img[ed&ok]*=.72; png('fig_energy.png',img)
