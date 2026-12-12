from liftcheck import *
import numpy as np
def pack(src,path,scale=2**44):
    f=np.load(src)
    a,M,d,h,alpha,od,b,s,t,k=f['params']
    v=F(str(round(1-3*float(alpha),10)))
    z=f['z'];x=f['x']
    assert z[-1]>0
    data=dict(z=list(map(int,np.rint(z*scale))),dims=list(map(int,[d,h,od,b,s,t,k])),a=str(float(a)),M=str(float(M)),v=str(v),scale=scale)
    data["extras"]=[2,1,2,"0"]
    gram0=[];p=0
    for b in sizes2(data):
        lo=np.tril_indices(b)
        a=np.zeros((b,b));q=p+b*(b+1)//2;a[lo]=x[p:q];p=q
        a=a+np.tril(a,-1).T
        w,u=np.linalg.eigh(a)
        a=(u*w.clip(0))@u.T
        gram0.extend(map(int,np.rint(a*scale+np.eye(b)*(b+1))[lo]))
    assert p==len(x)
    data['gram']=gram0
    with gzip.open(path,'wt') as f:json.dump(data,f,separators=(',',':'))
    check2(data)
if __name__=='__main__':pack(*sys.argv[1:3])
