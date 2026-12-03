import numpy as np,sys,time
from core import *
from scipy.optimize import minimize
from multiprocessing import Pool
def sph(a,b): return np.array([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)])
def bloch_rays(x):
    n=[sph(x[0],x[1]),sph(x[2],x[3]),sph(x[4],x[5]),sph(x[6],x[7])]
    Sv=sum(n); L=np.linalg.norm(Sv)
    if L>2: return None
    if L<1e-12: e=np.array([0,0,1.])
    else: e=Sv/L
    a=np.cross(e,[1,0,0]); 
    if np.linalg.norm(a)<1e-6: a=np.cross(e,[0,1,0])
    a/=np.linalg.norm(a); b=np.cross(e,a)
    u=np.cos(x[8])*a+np.sin(x[8])*b
    h=np.sqrt(max(0,1-L*L/4))
    n+= [-Sv/2+h*u,-Sv/2-h*u]
    return np.array(n)
def rays_from_bloch(n):
    rays=[[0,0,1]]*3
    for v in n:
        th=np.arccos(np.clip(v[2],-1,1)); ph=np.arctan2(v[1],v[0])
        rays.append([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph),0])
    return np.array(rays,complex)
def f(x):
    n=bloch_rays(x)
    if n is None: return 2.
    v=full_vis(rays_from_bloch(n),dettol=1e-7)
    return v if np.isfinite(v) else 2.
def run(seed):
    rng=np.random.default_rng(seed)
    for _ in range(100):
        x=rng.uniform(0,2*np.pi,9)
        if bloch_rays(x) is not None: break
    r=minimize(f,x,method='Nelder-Mead',options=dict(maxfev=400,xatol=1e-5,fatol=1e-8))
    return r.fun,r.x
if __name__=="__main__":
    t=time.time()
    with Pool(11) as p: out=p.map(run,range(int(sys.argv[1])))
    out.sort(key=lambda o:o[0])
    for fv,x in out[:8]:
        print(fv, np.round(bloch_rays(x),4).tolist())
    np.save('red_best.npy',out[0][1]); print(time.time()-t)
