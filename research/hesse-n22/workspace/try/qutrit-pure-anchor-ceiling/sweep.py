"""Pointwise floating diagnostics for the frozen pure-anchor quadratic score."""
import fast as f
from fast import O,F,np
from domains import factor
from functools import lru_cache
import sys,time
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize,brentq
from itertools import product
V0=.79313
vh=(1+4*np.cos(np.pi/9))/6
step=.001
def cap(v):
    a=(1-v)/3
    return 1-a*(3-4*a)-2*a*np.sqrt(2*(1-a)*(1-2*a))
def band(x):
    a,b=sorted(x[:2])
    if a<7/16:return 'outer'
    if a>=57/128:return 'high'
    if b>=57/128:return 'mixed'
    return 'low'
@lru_cache(None)
def meta(sign,k):
    O.D0=3000000;O.V0=2379390+k*3000;O.a0=(O.D0-O.V0)//3
    f.tensors.cache_clear();f.meta.cache_clear()
    return f.meta(sign)
@lru_cache(maxsize=32)
def coefficients(sign,x,region):
    terms=[]
    for k in [-1,0,1]:
        i,r,c,Q=meta(sign,k)
        p=np.array([f.trig(s,j)for j,s in enumerate(x)]).ravel()
        q=(p[None,:]**Q).prod(axis=1)
        terms.append(np.bincount(i,c*q[r],minlength=190*(f.N+1)).reshape(190,f.N+1))
    u,v,w=terms
    h,e=f.trig(x[2],2)
    a,b=f.trig(x[3],3)
    v0=v.copy()
    v0[f.pairs.index((2,6)),0]-=float(factor(region))*(sign*h*a+h*h*(a*a-b*b))
    return v0,(w-u)*.5,(w+u)*.5-v
def data(v,sign,x,region=None):
    if region is None:region=band(x)
    a,b,c=coefficients(sign,tuple(x),region)
    y=(v-V0)/step
    m=a+y*(b+y*c)
    M,d,C=f.transform()
    return m,M@m[:,1:].T,d,C
def score(v,sign,x,region=None,W=350):
    return float(f.dual(data(v,sign,x,region),W,0.)[0])
def curve(job):
    sign,x,region=job
    vals=[score(v,sign,x,region)for v in [V0,.79315,.7932,.7933,.7936,.794,.7945]]
    return sign,x,region,np.round(vals,9)
seeds=[
(-1,(.45543,.455555,.314,.77108),'high'),
(-1,(.45446,.45482,.31763,.77007),'high'),
(-1,(.4492,.4492,.375,.78125),'high'),
(-1,(57/128,57/128,.37,.78125),'low'),
(-1,(57/128,.452,.368,.78),'mixed'),
(-1,(7/16,.45,.36,.78),'outer'),
(1,(7/16,7/16,.001,.005),'low'),
(1,(57/128,.45,.001,.005),'mixed'),
(1,(7/16,.452,0.,0.),'outer'),
(1,(57/128,57/128,0.,0.),'high'),
(-1,(.45,.45,0,1.),'high'),
(-1,(.335,.335,0,0),'outer')]
def refine(job):
    sign,x,region,v,k=job
    l=7/16;r=57/128
    p,q={'outer':[(0,l),(0,.5)],'mixed':[(l,r),(r,.5)],'low':[(l,r)]*2,'high':[(r,.5)]*2}[region]
    def target(y):return score(v,sign,y,region)
    opt=minimize(target,x,method='Nelder-Mead',bounds=[p,q,(0,1),(0,1)],options={'maxiter':k,'xatol':2.e-5,'fatol':5.e-9})
    return v,sign,region,opt.fun,opt.x
if __name__=="__main__":
    h=brentq(lambda v:cap(v)-.64,.79313,.798)
    print("V0",V0,"cut", (V0-vh)/(1+2*V0),"cap V0",cap(V0),"cap .64 at",h,flush=True)
    t=time.perf_counter()
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for x in ex.map(curve,seeds):print(*x,'sec',round(time.perf_counter()-t,1),flush=True)
        for x in ex.map(refine,[(*seeds[i],v,int(sys.argv[2]))for v in [.79313,.79318]for i in [0,3,4,5,6,9]]):print(*x,'sec',round(time.perf_counter()-t,1),flush=True)
