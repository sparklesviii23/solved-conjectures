"""Convert numerical SOCP duals into a list of integer witnesses. Discovery only."""
from real import *
from pathlib import Path
import json,gzip
def extract(p):
    z=p.dual[1:]
    for ids,E in p.linear:
        for i,H,w in zip(ids,E,z):
            if w<=1e-8:continue
            if len(i)==3:
                e=np.linalg.eigh(H)[1][:,:,-1].T
                yield i,e,w
            elif len(i)==2:
                e=np.linalg.eigh(H[0])[1][:,-1]
                yield [i[0],i[1],i[1]],np.column_stack([e,comp(e)]),w
        z=z[len(ids):]
    z=z[p.n*4:]
    for (mode,ids,X,B),A in zip(p.conic,p.socs):
        r=len(ids)*A.shape[1]
        q=z[:r].reshape(len(ids),-1)
        z=z[r:]
        for i,u,v,t in zip(ids,X,B,q):
            if t[0]<1.e-8:continue
            d=norm(t[1:])
            a=t[1:]/d if d>0 else np.eye(len(t)-1)[0]
            for sign in (-1,1):
                w=(t[0]+sign*d)/2
                if w<1.e-8:continue
                if mode=='tilt':
                    yield i,u+sign*(a[0]+1j*a[1])*v,w
                else:
                    U=np.linalg.eigh(np.einsum('iab,i->ab',pauli[1:],sign*a))[1]
                    yield i,np.column_stack([u,v@U[:,::-1]]),w
    assert len(z)==0
def integer(X):
    return np.rint(np.stack([X.real,X.imag],axis=-1)*2**40).astype('int64').tolist()
def weights(r,E):
    from scipy.optimize import minimize_scalar
    r=normalize(r)
    result=[]
    for v,H in zip(r,E):
        B=H/np.trace(H).real
        def rate(log_l):
            l=np.exp(log_l)
            return (np.linalg.eigvalsh(B-l*P(v))[-1]-20687/300000)/l
        opt=minimize_scalar(rate,bounds=(-2,10),method="bounded")
        assert opt.success and opt.fun<0
        result.append([int(np.sqrt(-opt.fun)*10**7)-2,round(np.exp(opt.x)*10**10)])
    return result
def one(key,r):
    p=Problem(r)
    p.binary();p.anchors();p.polars();p.tilts()
    x=p.solve(5.e-10)
    effects=np.zeros((6,3,3),complex)
    lst=[]
    for i,U,w in extract(p):
        assert np.linalg.norm(U@star(U)-I)<1.e-8
        np.add.at(effects,np.array(i),w*projectors(U))
        lst.append([list(map(int,i)),integer(U),round(w*2**40)])
    Q=comp(r)
    e=np.linalg.eigvalsh(star(Q)@effects@Q)[:,-1]
    margins=alpha*effects.trace(axis1=1,axis2=2).real-e
    err=abs(np.min(margins)+x[-1]/6)
    assert err<1.e-5 and np.min(margins)>1.e-5
    print(key,len(lst),x[-1],float(err),flush=True)
    return [key,integer(r),lst,weights(r,effects)]
def cases():
    yield from six()
    for path in sorted(Path('.').glob('*_1_43.npz')):
        with np.load(path) as a:yield path.stem,a['r']
if __name__=='__main__':
    data=[one(i,r) for i,r in cases()]
    assert len(data)==33
    Path('proof.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
