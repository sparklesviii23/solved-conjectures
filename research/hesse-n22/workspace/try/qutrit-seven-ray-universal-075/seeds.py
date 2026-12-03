"""Generate feasible complex ray sets, including explicit boundary-weight witnesses."""
from pathlib import Path
import sys
import json
import numpy as np
from itertools import product
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'qutrit-dual-game-k7'
sys.path.insert(0,str(OLD))
from lock import hesse
from kappa import kappa_star
SEED=207075
def unit(r):
    return r/np.linalg.norm(r,axis=-1,keepdims=True)
def pack(r):return [r.real.tolist(),r.imag.tolist()]
def unpack(x):return np.array(x[0])+1j*np.array(x[1])
def conf(x):
    x=np.array(x); h=x.size//2
    return unit((x[:h]+1j*x[h:]).reshape(-1,3))
def draw():
    rng=np.random.default_rng(SEED); cases=[]
    def add(name,r,w=None,keep=False):
        r=unit(np.array(r,dtype=complex)); k,weights=kappa_star(r)
        if w is None:w=np.maximum(weights,0)
        w=np.array(w);w=w/w.sum()
        S=np.einsum('i,ij,ik->jk',w,r,r.conj());ev=np.linalg.eigvalsh(S)
        ratio=ev[-1]/ev[0]
        if ratio>2+3e-7:return
        cases.append(dict(name=name,r=pack(r),weights=w.tolist(),cond=ratio,kstar=k,keep=keep))
    H=hesse()[:7];add('Hesse',H,[1]*6+[0],True)
    ar=json.loads((OLD/'autopsy.json').read_text())
    for i,rec in enumerate(ar):
        add('fail56-'+str(i),np.array(rec['R_re'])+1j*np.array(rec['R_im']),keep=True)
    for name,file,key in [('anch',OLD/'kill_k7_2.0_anch.json','v'),('lock',OLD/'kill_k7_2.0_lock.json','v'),
                        ('gplus',ROOT.parent/'qutrit-dual-anatomy/gplus_polish.json','rho')]:
        for i,row in enumerate(sorted(json.loads(file.read_text()),key=lambda row:row[key],reverse=key=='rho')[:4]):
            add(name+'-'+str(i),conf(row['x']),keep=True)
    def gaussian(*args):return rng.normal(size=args)+1j*rng.normal(size=args)
    def extra(r,n,near):
        return list(r)+[unit(r[j%len(r)]+near*gaussian(3)) for j in range(7-len(r))]
    for n in range(3,8):
        for j in range(27):
            r=gaussian(n,3)
            q=np.linalg.qr(r)[0]; U=np.linalg.qr(gaussian(3,3))[0]
            ratio=[2,2,1.98,1.8,1.3][j%5];ev=[1,rng.uniform(1,ratio),ratio]
            rr=q@(U*np.sqrt(ev))@U.conj().T
            w=np.sum(abs(rr)**2,axis=1)
            rays=unit(rr);amp=(0,1e-8,1e-3,.1,1)[j%5]
            add(f'whiten-{n}-{j}',extra(rays,n,amp),list(w)+[0]*(7-n))
    for j in range(85):
        e=10**rng.uniform(-4,-.3);r=unit(H+e*gaussian(7,3))
        add(f'hesse-perturb-{j}',r)
    for n in range(3,8):
        for j,(k,p) in enumerate(product(range(2,n),[(.25,.25,.5),(.4,.4,.2),(.333,.2225,.4445),(1/3,)*3])):
            z=np.exp(2j*np.pi*np.arange(n)/n)
            r=np.array([z**0,z,z**k]).T*np.sqrt(p)
            add(f'cyclic-{n}-{j}',extra(r,n,0),[1]*n+[0]*(7-n))
    for j in range(20):
        r=unpack(cases[1+j%4]['r']);eps=10**rng.uniform(-4,-.5)
        add(f'cluster-{j}',unit(r+eps*gaussian(7,3)))
    return cases
if __name__=='__main__':
    data=draw();(ROOT/'seeds.json').write_text(json.dumps(data,separators=(',',':')))
    print('admitted',len(data))
