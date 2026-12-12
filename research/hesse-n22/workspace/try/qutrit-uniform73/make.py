from cert import *
import numpy as np
def pack(src,path,scale=2**44):
    f=np.load(src);D=int(f['D']);N=int(f['N']);v=F(str(float(f['v'])))
    t=f['t'];x=f['x']
    assert len(t)==35
    data=dict(t=list(map(int,np.rint(t*scale))),D=D,v=str(v),scale=scale)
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
    check(data)
    with gzip.open(path,'wt') as f:json.dump(data,f,separators=(',',':'))
if __name__=='__main__':pack(*sys.argv[1:3])
