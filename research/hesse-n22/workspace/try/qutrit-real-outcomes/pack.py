"""Numerical exporter. A rounded lower-triangular factor defines each Gram matrix."""
from kernel import *
import numpy as np
import gzip,json
from pathlib import Path
import real
def grams(q,d,cap):
    for n,h in [(4,q),(3,d)]:
        for mode,sb,g in families(n,h):
            for f,_ in real.multipliers(n,mode):
                yield 'local',mode,n,list(f[:n]),sb,g
    for mode,l,g in kernel_list(q):
        yield 'spin',mode,3,l,(),g
    if cap:
        for md,sb,g in families(3,cap):
            if md!='T' or sb:continue
            for e,w in real.multipliers(3,'T'):
                if max(e)>1:continue
                yield 'cap','S',3,e,sb,g
def make(fn,out,q,d):
    assert not env('OMIT') and not env('ID')
    if env('BERN'):
        import multi
        real.multipliers=multi.mult
    data=np.load(fn+'.npz')
    unit=10**14
    z=[round(t*unit*unit) for t in data['z']]
    code=[key[1:] for key,_,_ in signed(q)]
    assert len(code)+1==len(z)
    flat=iter(data['x']);vector=[];blocks=[];minimum=0
    for tp,mode,n,f,sb,g in grams(q,d,int(env("CAP",0))):
        if g not in vector:vector.append(g)
        m=len(g);ix=np.tril_indices(m)
        mat=np.zeros((m,m))
        mat[ix]=[next(flat) for _ in ix[0]]
        mat=mat+np.tril(mat,-1).T
        lam=np.linalg.eigvalsh(mat)[0];minimum=min(minimum,lam)
        shift=max(0.,-lam)+max(1.,np.max(np.abs(mat)))*1.e-15
        L=np.linalg.cholesky(mat+shift*np.eye(m))
        lower=[round(t*unit) for t in L[ix]]
        blocks.append([tp,mode,n,f,sb,vector.index(g),lower])
    assert next(flat,None) is None
    W=[unit**2,str(1-3*al),z,code,vector,blocks]
    print('visibility',1-3*al,'target',z[-1]/unit**2,'roundoff minimum',minimum)
    print('signed',len(code),'vectors',len(vector),'Gram matrices',len(blocks),'entries',len(data['x']))
    Path(out+'.json.gz').write_bytes(gzip.compress(json.dumps(W,separators=(',',':')).encode(),mtime=0))
if __name__=="__main__":make(*sys.argv[1:3],*map(int,sys.argv[3:5]))
