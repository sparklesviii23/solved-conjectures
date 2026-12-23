"""Checks an optimised body (gauge function, shape_*.json) in two ways.
1. test_bodies.cap (caps in polar coordinates, 48 x 28 nodes) and an adaptive search for zeros of the torque over all orientations.
2. A closed triangle mesh of the body is cut by the water plane, triangle by triangle, and the cap volume and centroid are summed exactly.
usage: test_shape.py file.json [density ...]"""
import sys,json,numpy as np
args=sys.argv[1:]; sys.argv=[sys.argv[0],'none']
import test_bodies as T
from shape_opt import Gauge,dirs
def mesh(rad,nt,np_):
    th=np.linspace(0,np.pi,nt+1); ph=np.arange(np_)*2*np.pi/np_; o=dirs(np.repeat(th[1:-1],np_),np.tile(ph,nt-1)); o=np.r_[[[0,0,1.]],o,[[0,0,-1.]]]; X=o*rad(*o.T)[:,None]; q=lambda i,j:1+(i-1)*np_+j%np_; F=[]
    for j in range(np_):
        F.append((0,q(1,j),q(1,j+1))); F.append((len(X)-1,q(nt-1,j+1),q(nt-1,j)))
    i,j=np.meshgrid(np.arange(1,nt-1),np.arange(np_),indexing='ij'); a,b,c,d=q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1); return X,np.r_[np.array(F),np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)]
def tet(P):   # signed volume and first moment of the cone from the origin over triangles P (n,3,3)
    v=np.einsum('ij,ij->i',P[:,0],np.cross(P[:,1],P[:,2]))/6; return v.sum(),(v[:,None]*P.sum(1)/4).sum(0)
def clip(X,F,v,t):
    """volume and first moment of {x in mesh: x.v>=t}: clipped triangles, cones from the point t*v (which lies in the cutting plane)"""
    o=t*v; Y=X-o; h=Y@v; H=h[F]; k=(H>0).sum(1); P=[Y[F[k==3]]]
    for n in (1,2):
        G=F[k==n]; Hg=h[G]; odd=np.argmax(Hg>0,1) if n==1 else np.argmin(Hg>0,1); r=np.arange(len(G)); a,b,c=[G[r,(odd+s)%3] for s in range(3)]; A,B,C=Y[a],Y[b],Y[c]; ha,hb,hc=h[a][:,None],h[b][:,None],h[c][:,None]; p=A+(B-A)*ha/(ha-hb); q=A+(C-A)*ha/(ha-hc)
        P+= [np.stack([A,p,q],1)] if n==1 else [np.stack([p,B,C],1),np.stack([p,C,q],1)]
    V,M=tet(np.concatenate(P)); return V,M+V*o
def mesharm(X,F,v,rho):
    V,M=tet(X[F]); G=M/V; lo,hi=(X@v).min(),(X@v).max()
    for _ in range(60):
        t=(lo+hi)/2; w,m=clip(X,F,v,t)
        if w>rho*V: lo=t
        else: hi=t
    d=m/w-G; return d-(d@v)*v
if __name__=='__main__':
    bad=0
    def rep(ok,s):
        global bad; bad+=not ok; print('PASS' if ok else 'FAIL',s,flush=True)
    d=json.load(open(args[0])); c=np.array(d['c']); g=Gauge([tuple(q) for q in d['nm']]); rad=lambda x,y,z:1/g.val(c,np.stack([x,y,z],-1)); vol,G=T.whole(rad); R=(3*vol/4/np.pi)**(1/3)
    a,p=np.meshgrid(np.linspace(1e-3,np.pi-1e-3,721),np.linspace(0,np.pi/2,181),indexing='ij'); H=g.hess(a.ravel(),p.ravel()); A,B,C=1+H[0]@c,1+H[1]@c,H[2]@c; k=((A+B)/2-np.sqrt((A-B)**2/4+C*C)).min(); r=rad(*dirs(a.ravel(),p.ravel()).T)
    rep(k>0,f'convex: smallest eigenvalue of Hess u + u is {k:.4f} on 130501 points; radius between {r.min()/R:.3f} R and {r.max()/R:.3f} R')
    V=T.fib(6); rho0=d['rho']; D=T.cap(rad,V,rho0)[1]; e=[]
    for n in (90,180): X,F=mesh(rad,n,2*n); e.append(max(np.linalg.norm(mesharm(X,F,v,rho0)-q) for v,q in zip(V,D)))
    rep(e[1]<e[0]/3 and e[1]<2e-4,f'mesh cut against polar integration, 6 orientations: largest difference of the arm {e[0]:.1e} (n=90), {e[1]:.1e} (n=180); arms {np.linalg.norm(D,axis=1).min():.1e}..{np.linalg.norm(D,axis=1).max():.1e}')
    for rho in [float(x) for x in args[1:]] or [rho0]:
        mx=[0]
        def fld(v): D=T.cap(rad,v,rho)[1]; mx[0]=max(mx[0],np.linalg.norm(D,axis=1).max()); return D
        z,n,lo=T.zeros(fld); print(f'{"PASS" if z==0 else "NOTE"} rho={rho:.5f}: {"exactly two equilibria" if z==0 else "more than two equilibria"} ({n} orientations); smallest arm/(R sin theta) {lo/R:.2e}; largest arm {mx[0]/R:.2e} R',flush=True)
        if rho==rho0: bad+=z>0
    print('test_shape:','ALL PASS' if not bad else f'{bad} FAIL'); sys.exit(bad>0)
