"""Floating point discovery and integer rounding. Only verify.py certifies."""
from screen import *
from discover import herm
import gzip,json
from concurrent.futures import ProcessPoolExecutor
from itertools import permutations
SCALE=10**11
def pack(A):
    i,j=np.triu_indices(3,k=1)
    return np.rint(SCALE*np.concatenate([A.diagonal(axis1=-2,axis2=-1).real,
                                        A[...,i,j].real,A[...,i,j].imag],axis=-1)).astype(np.int64)
def unpack(X):
    i,j=np.triu_indices(3,k=1)
    B=X[...,:3,None]*I.astype(complex)
    B[...,i,j]=X[...,3:6]+1j*X[...,6:9]
    B[...,j,i]=B[...,i,j].conj()
    return B
def round_blocks(z,n=6,cut=1.e-8):
    Z=np.array([herm(y)for y in z[1+4*n:].reshape(-1,21)])
    nb=n*(n-1)
    B=9*pack(Z[:nb])
    T=pack(Z[nb:].reshape(-1,3,3,3))
    r=T[:,:,:3].sum(axis=-1,keepdims=True)
    T=3*T
    T[:,:,:3]-=r
    T=3*T-T.sum(axis=1,keepdims=True)
    T[:,:,:3]+=r.sum(axis=1,keepdims=True)
    sel=(B[:,:3].sum(axis=1)>cut*9*SCALE)
    B[~sel]=0
    gap=np.maximum(0,8-np.floor(np.linalg.eigvalsh(unpack(B))[:,0]).astype(np.int64))
    B[sel,:3]+=gap[sel,None]
    sel=(T[:,0,:3].sum(axis=1)>cut*9*SCALE)
    T[~sel]=0
    gap=np.maximum(0,8-np.floor(np.linalg.eigvalsh(unpack(T)).min(axis=(1,2))).astype(np.int64))
    T[sel,:,:3]+=gap[sel,None,None]
    return [[i,x.tolist()]for i,x in enumerate(B)if x.any()],[[i,x.tolist()]for i,x in enumerate(T)if x.any()]
def one(task):
    i,V,g=task
    val,stat,c,z,res=many(V[g],v=vH)
    B,T=round_blocks(z,len(g))
    return (i,g.tolist(),B,T)
def main():
    d=np.load(src/'corpus.npz')
    dat=np.load("six.npz")['data']
    todo=[]
    for i in np.where((d["n"]>=6)&(d["n"]<=9))[0]:
        rows=dat[dat[:,0]==i]
        x=rows[rows[:,2].argmin()]
        if x[2]>=-1.e-6:continue
        todo.append((int(i),d["rays"][i],x[-6:].astype(int)))
    with ProcessPoolExecutor(max_workers=4) as ex:
        data=list(ex.map(one,todo,chunksize=8))
    print("frames",len(data),"binary",sum(len(t[2])for t in data),"ternary",sum(len(t[3])for t in data))
    with gzip.GzipFile("effects.json.gz",mode="wb",mtime=0)as out:
        out.write(json.dumps(data,separators=(',',':')).encode("ascii"))
if __name__=="__main__":main()
