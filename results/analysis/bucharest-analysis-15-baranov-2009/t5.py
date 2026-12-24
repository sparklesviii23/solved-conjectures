import sys; sys.path.insert(0,'.')
import numpy as np, ttoexact as X, time
def mob(a,z): return (a+z)/(1+np.conj(a)*z)
def adapted_grid(a, rs, nang, nb):
    pts=[0j]
    for aj in a:
        for r in rs:
            m=1 if r==0 else nang
            pts+=list(mob(aj, r*np.exp(2j*np.pi*(np.arange(m)+0.5)/m)))
    for t in np.arange(0,8,0.5):
        r=1-2.0**-t; m=int(min(400,8/(1-r)))
        pts+=list(r*np.exp(2j*np.pi*np.arange(m)/m))
    pts+=list(np.exp(2j*np.pi*np.arange(nb)/nb))
    return np.array(pts)
rng=np.random.default_rng(5)
cfg={}
cfg['tree3']=[(1-2.0**-j)*np.exp(2j*np.pi*(k+0.5)/2**j) for j in range(1,4) for k in range(2**j)]
cfg['horo12']=[ (lambda w:(w-1j)/(w+1j))(x+1j) for x in np.arange(-6,6)*1.5]
cfg['diam14']=[np.tanh(0.6*k) for k in range(-7,7)]
cfg['rand16']=list(0.95*np.sqrt(rng.random(16))*np.exp(2j*np.pi*rng.random(16)))
cfg['twoclus']=[0.3*np.exp(2j*np.pi*k/6) for k in range(6)]+[mob(0.97,0.3*np.exp(2j*np.pi*k/6)) for k in range(6)]
cfg['tangent']=[ (1-2.0**-k)*np.exp(1j*2.0**(-k/2)) for k in range(2,16)]
for name,a in cfg.items():
    t=time.time()
    g=adapted_grid(a,[0,0.5,0.8,0.95],6,200)
    f=adapted_grid(a,[0,0.3,0.6,0.8,0.9,0.95,0.98,0.995],16,1000)
    (b,th),T,R=X.search(a,g,f,iters=6,restarts=1)
    print(name,len(a),'ratio %.3f'%b,'%.0fs'%(time.time()-t),flush=True)
