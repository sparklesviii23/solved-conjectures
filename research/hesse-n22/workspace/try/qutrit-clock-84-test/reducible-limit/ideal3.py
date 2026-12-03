import numpy as np,sys,cma,warnings
warnings.filterwarnings("ignore")
from core import *
from itertools import combinations
from multiprocessing import Pool
def sph(a,b): return np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)])
def ray(v):
    th=np.arccos(np.clip(v[2],-1,1)); ph=np.arctan2(v[1],v[0])
    return np.array([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph),0])
def points(x,mult):
    # last two points have mult 1
    k=len(mult)-2
    n=[sph(x[2*i],x[2*i+1]) for i in range(k)]
    Sv=sum(m*v for m,v in zip(mult,n)); L=np.linalg.norm(Sv)
    if L>2-1e-9: return None
    e=Sv/L if L>1e-12 else np.array([0,0,1.])
    a=np.cross(e,[1,0,0])
    if np.linalg.norm(a)<1e-6: a=np.cross(e,[0,1,0])
    a/=np.linalg.norm(a); b=np.cross(e,a)
    u=np.cos(x[2*k])*a+np.sin(x[2*k])*b; h=np.sqrt(max(0,1-L*L/4))
    return n+[-Sv/2+h*u,-Sv/2-h*u]
def mix(up,um,k,th,ch):
    return np.stack([up,np.cos(th)*um+np.exp(1j*ch)*np.sin(th)*k,-np.exp(-1j*ch)*np.sin(th)*um+np.cos(th)*k],axis=1)
def perp2(psi): return np.array([-psi[1].conj(),psi[0].conj(),0])
def plane_basis(P,t):
    C=(P[t[0]]+W**2*P[t[1]]+W*P[t[2]])[:2,:2]
    u,s,vh=np.linalg.svd(C); U=u@vh
    ev,V=np.linalg.eig(U); Q,_=np.linalg.qr(V)
    B=np.zeros((3,3),complex);B[:2,:2]=Q;B[2,2]=1
    return B
def build(x,mult,parts="abcd",clean=True):
    npt=len(mult); k0=2*(npt-2)+1
    pts=points(x[:k0],mult)
    if pts is None: return None
    d=[ray(v) for v in pts]
    for i,j in combinations(range(npt),2):
        if abs(np.vdot(d[i],d[j]))>1-1e-6: return None
    e3=np.array([0,0,1.+0j])
    rays=[e3]*3; first=[]
    for m,r in zip(mult,d):
        first.append(len(rays)); rays+=[r]*m
    P=projs(np.array(rays)); lib=[]
    for i,j in combinations(first,2): lib.append(clock_basis(P,0,i,j)[0])
    if clean:
        for t in combinations(first,3): lib.append(plane_basis(P,t))
    p=x[k0:]; n=0
    if 'a' in parts:
        for psi in d: lib.append(mix(psi,e3,perp2(psi),p[n],p[n+1]));n+=2
    if 'b' in parts:
        for a in range(npt):
            if mult[a]<2: continue
            for xx in range(npt):
                if xx==a: continue
                H=(np.outer(d[xx],d[xx].conj())-np.outer(d[a],d[a].conj()))[:2,:2]
                w,V=np.linalg.eigh(H)
                lib.append(mix(np.append(V[:,1],0),np.append(V[:,0],0),e3,p[n],p[n+1]));n+=2
    if 'c' in parts:
        for a in range(npt):
            if mult[a]>=2: lib.append(mix(e3,d[a],perp2(d[a]),p[n],p[n+1]));n+=2
    if 'd' in parts:
        G=(p[n:n+9]+1j*p[n+9:n+18]).reshape(3,3); Q,_=np.linalg.qr(G); lib.append(Q);n+=18
    return P,lib,pts
def nparams(mult):
    npt=len(mult); nd=sum(1 for m in mult if m>=2)
    return 2*(npt-2)+1+2*npt+2*nd*(npt-1)+2*nd+18
MULT=tuple(int(c) for c in sys.argv[2]) if len(sys.argv)>2 else (1,)*6
CLEAN=(len(sys.argv)<=3 or sys.argv[3]!="noclean")
def f(x):
    r=build(x,MULT,clean=CLEAN)
    if r is None: return 2.
    v=vis(r[1],r[0])
    return v if np.isfinite(v) else 2.
def run(seed):
    rng=np.random.default_rng(seed); N=nparams(MULT)
    for _ in range(1000):
        x0=rng.uniform(0,2*np.pi,N)
        if build(x0,MULT) is not None: break
    es=cma.CMAEvolutionStrategy(x0,0.5,{'seed':seed+1,'verbose':-9,'maxfevals':int(sys.argv[1]),'popsize':24})
    es.optimize(f)
    return es.result.fbest,es.result.xbest
if __name__=="__main__":
    with Pool(11) as p: out=p.map(run,range(11))
    out.sort(key=lambda o:o[0])
    for fv,x in out: print(fv)
    print(np.round(build(out[0][1],MULT)[2],4).tolist())
    np.save('ideal3_%s_%s.npy'%(''.join(map(str,MULT)),CLEAN),out[0][1])
