"""Floating proposal to integers, then exact replay."""
from proof import *
import numpy as np
def pack(src,path,scale=2**44):
    f=np.load(src);D=int(f['D']);N=int(f['N']);R=F(str(float(f['R'])))
    t=f['t'];x=f['x'];z=f['z']
    assert len(t)==35 and R>1 and z[-1]>0
    data=dict(t=list(map(int,np.rint(t*scale))),D=D,R=str(R),scale=scale,N=N)
    gram0=[];p=0
    sizes=3*[len(it) for k,g,it in blocks(D)]+[len(it) for g,it in scalar_blocks(D)]
    for b in sizes:
        lo=np.tril_indices(b)
        a=np.zeros((b,b));q=p+b*(b+1)//2;a[lo]=x[p:q];p=q
        a=a+np.tril(a,-1).T
        w,u=np.linalg.eigh(a)
        a=(u*w.clip(0))@u.T
        gram0.extend(map(int,np.rint(a*scale+np.eye(b)*(b+1))[lo]))
    assert p==len(x)
    data['gram']=gram0
    abc=z[len(t):-2].reshape(-1,3).copy()
    abc[:,0]-=5e-7
    data['abc']=np.rint(abc*scale).astype(np.int64).tolist()
    data['mu']=min(0,round(float(z[-2])*scale))
    data['delta']=int(.95*z[-1]*scale)
    check(data)
    with gzip.open(path,'wt') as f:json.dump(data,f,separators=(',',':'))
if __name__=='__main__':pack(*sys.argv[1:3])
