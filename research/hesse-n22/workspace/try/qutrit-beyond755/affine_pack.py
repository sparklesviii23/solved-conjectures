"""Pack a candidate and write explicit rows for both original and affine squares."""
import affine
import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-three-quarters'))
import export as ex
from verifyk import *
def pack(src,path,v):
    d=4;scale=2**45
    f=np.load(src)
    z=list(map(int,np.rint(f['z']*scale)));x=f['x']
    assert z[-1]>0
    data=dict(dims=[2,0,12,10,6,2],lo='0.4',v=str(F(v)),scale=scale,four=4,binary=4,side=6)
    _,_,alpha,lo,hi=config(data)
    p=0
    def read(sizes):
        total=[]
        nonlocal p
        for n in sizes:
            tr=np.tril_indices(n)
            A0=np.zeros((n,n));q=p+n*(n+1)//2;A0[tr]=x[p:q];p=q
            A0=A0+np.tril(A0,-1).T
            w,u=np.linalg.eigh(A0)
            A0=(u*w.clip(0))@u.T
            total.extend(map(int,np.rint(A0*scale+np.eye(n)*(n+1))[tr]))
        return total
    data['gram4']=read(len(g) for k,h,g in split.pieces(d,0))
    data['minor']=read(len(g) for k,h,f,g in minor_lists(d))
    new=[]
    for mode,k,e,g in affine.lists(d):
        new.append([mode,e,[(u or [],f) for u,f in g],read([len(g)])])
    data['gram']=read(sizes3(data))
    assert p==len(x)
    gram=list(four.qgram(d,0,float(alpha),float(lo),float(hi)))
    row=set(h for _,_,cols in gram for col in cols for h in col)
    zero=list(four.zeroes(2*d+1,0))
    row.update(k for col in zero for k in col)
    data['zero']=z[:len(zero)];it=iter(z[len(zero):])
    data['transfer']=[[k,a,b,list(x),j,next(it)] for (k,a,b,x) in sorted(row) for j in four.usable((k,a,b,x),0)]
    for _ in sorted(h for h in row if h[0]>=4):next(it)
    data['z']=list(it)
    assert len(data['z'])==290
    out={k:data[k] for k in ('v','scale','z','transfer')}
    out.update(triples=list(ex.small(data)),quartets=list(ex.large(data,d)),kernels=new,zeros=list(ex.zeros(data,d)))
    with open(path,'wb') as f:f.write(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':pack(*sys.argv[1:])
