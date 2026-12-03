"""Generate upper witnesses for large all-pair instances."""
from certgen import *
from hermitian_data import symmetrize
def run(key):
    f=getframe(key);D=prep(f);n,d=f.shape
    (v,W,*_),_=fit(f,D,stages=[(.01/n,100),(.001/n,160),(.0002/n,200),(.00005/n,220)])
    W-=W[0].copy();Z=[]
    for i,j in itertools.combinations(range(n),2):
        e,U=np.linalg.eigh(W[i]-W[j]);Z.append((U*e.clip(0))@U.conj().T+1e-9*np.eye(d))
    print(key,v,flush=True)
    (p/f'pairdual_{key}.gz').write_bytes(gzip.compress(json.dumps(symmetrize(dict(W=packc(W),Z=packc(np.array(Z))))).encode(),mtime=0))
if __name__=='__main__':
 for key in sys.argv[1:]:run(key)
