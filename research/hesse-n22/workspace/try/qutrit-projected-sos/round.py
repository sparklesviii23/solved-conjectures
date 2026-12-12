from verify import *
import numpy as np
data=np.load(sys.argv[1]);n=int(data["n"]);D=int(data['deg'][0]);x=data['x']
scale=2**44
out=[round(float(t)*scale) for t in x[:30]]
p=30
for _ in range(3):
    for k,g,it in blocks(D):
        b=len(it);a=np.zeros((b,b));q=p+b*(b+1)//2;a[np.tril_indices(b)]=x[p:q];p=q
        a=a+np.tril(a,-1).T
        w,v=np.linalg.eigh(a)
        a=(v*w.clip(0))@v.T
        out.extend(map(int,np.rint(a*scale+np.eye(b)*b)[np.tril_indices(b)]))
assert p==len(x)
verify(out,n)
with gzip.open(HERE/f'cert{n}.json.gz','wt') as f:json.dump(out,f,separators=(',',':'))
