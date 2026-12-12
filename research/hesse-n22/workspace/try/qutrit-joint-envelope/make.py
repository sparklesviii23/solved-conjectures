from cert import *
import numpy as np
x=np.load(sys.argv[1])['x'];D=int(sys.argv[2]);v=F(sys.argv[3])
scale=2**44
out=[round(float(t)*scale) for t in x[:36]]
p=36
for mode in 'TBS':
    for k,g,it in blocks(D):
        b=len(it);a=np.zeros((b,b));q=p+b*(b+1)//2;a[np.tril_indices(b)]=x[p:q];p=q
        a=a+np.tril(a,-1).T
        w,u=np.linalg.eigh(a)
        a=(u*w.clip(0))@u.T
        out.extend(map(int,np.rint(a*scale+np.eye(b)*b)[np.tril_indices(b)]))
assert p==len(x)
T=check(out,D,v)
print('correction',float((out[35]-T[35])/scale))
with gzip.open(sys.argv[4],'wt') as f:json.dump(dict(D=D,v=str(v),x=out,scale=scale),f,separators=(',',':'))
