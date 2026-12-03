"""A fixed small falsification panel, without trace-band fitting."""
import numpy as np
from test_clock import trial,OMEGA,hesse
from itertools import product

def frame_costs(rays,angles,skews,traces):
    out=[]
    for u,vec,r,t in zip(rays,angles,skews,traces):
        a=vec-u*(u.conj()@vec)
        a=a/np.linalg.norm(a)
        out.append(t*((1-r)*(np.eye(3)-u[:,None]@u.conj()[None,:])/2+r*np.outer(a,a.conj())))
    return np.array(out)
def panel():
    rng=np.random.default_rng(18311)
    iso=hesse();rays=np.linalg.eigh(iso)[1][:,:,0]
    for tag in ('Hesse','tight-9','tight-6'):
        n=6 if tag=='tight-6' else 9
        for k in range(12):
            if tag!='Hesse':
                z=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
                f=np.linalg.qr(z)[0];rays=f/np.linalg.norm(f,axis=1)[:,None]
            angles=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
            skews=np.ones(n)*([0,.45,.95][k%3])
            tr=np.exp(rng.uniform(-.65,.65,n)) if k//3%2 else np.ones(n)
            val,ids=trial(frame_costs(rays,angles,skews,tr))
            yield tag,k,val,ids
if __name__=='__main__':
    a=list(panel())
    for tag in ('Hesse','tight-9','tight-6'):
        print(min((e for e in a if e[0]==tag),key=lambda e:e[2]))
