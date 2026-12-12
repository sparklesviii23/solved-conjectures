from build import *
import csv, gzip
from functools import lru_cache

with gzip.open('checkrows.csv.gz','rt') as f:
    rows={r['frame_id']:r for r in csv.DictReader(f)}
fixed={}
for path in ('corpus.npz','geodesics.npz'):
    with np.load(path) as a:
        for i,n,r,w in zip(a['frame_id'],a['n'],a['rays'],a['weights']):
            fixed[i]=(r[:n],w[:n])
@lru_cache(None)
def triples(n):
    return np.array(list(combinations(range(n),3)))
def frame(i):
    if i in fixed:return fixed[i]
    z=int(i[1:3])
    Y=make_frame(ZONES[z],20261201+100000*z+int(i[4:]))
    v=np.linalg.norm(Y,axis=1)
    return Y/v[:,None],v**2
def check(i,r,w):
    tri=triples(len(w))
    d=abs(np.linalg.det(r[tri]))**2
    g=abs(r.conj()@r.T)**2
    z=rows[i]
    return [abs(d.max()-float(z['triple_det_max'])),
            abs(g[np.triu_indices(len(w),1)].max()-float(z['x_max'])),
            abs(w.min()-float(z['cone_weight_min'])),
            np.linalg.norm((r.T*w)@r.conj()-np.eye(3))]
if __name__=='__main__':
    print(len(fixed),len(rows))
    err=np.array([check(i,*frame(i)) for i in rows])
    print("errors by column",err.max(0))
    for j in np.flatnonzero(err.max(1)>1.e-7)[:6]:
        i=list(rows)[j]
        print(i,err[j])
    assert err.max()<1.e-7
