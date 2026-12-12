from verify4 import *
import numpy as np,os
def pack(src,path,scale=2**44):
    f=np.load(src)
    D,inc,alpha,m,a,b,c,k=f['params']
    v=F(str(round(1-3*float(alpha),10)))
    z=f['z'];x=f['x']
    assert z[-1]>0
    data=dict(z=list(map(int,np.rint(z*scale))),dims=list(map(int,[D,inc,a,b,c,k])),lo=str(float(m)),v=str(v),scale=scale)
    if os.getenv('TOP'):data['hi']=os.getenv('TOP')
    data["side"]=int(os.getenv("SIDE",6))
    gram0=[];p=0
    for b in sizes3(data):
        lo=np.tril_indices(b)
        a=np.zeros((b,b));q=p+b*(b+1)//2;a[lo]=x[p:q];p=q
        a=a+np.tril(a,-1).T
        w,u=np.linalg.eigh(a)
        a=(u*w.clip(0))@u.T
        gram0.extend(map(int,np.rint(a*scale+np.eye(b)*(b+1))[lo]))
    assert p==len(x)
    data['gram']=gram0
    with gzip.open(path,'wt') as f:json.dump(data,f,separators=(',',':'))
    check3(data)
if __name__=='__main__':pack(*sys.argv[1:3])
