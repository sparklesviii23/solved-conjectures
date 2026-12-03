"""Minimize the fixed-assignment visibility by local moves on Parseval frames."""
from certgen import *
def run(d,key):
    f=getframe(key);best=canonical(f,basis(f));rng=np.random.default_rng(19751+d)
    for it in range(120):
        n=len(f);df=rng.normal(size=f.shape)+1j*rng.normal(size=f.shape)
        g=f+(.26,.12,.045,.018,.006)[it%5]*df/np.sqrt(n)
        e,U=np.linalg.eigh(g.conj().T@g);g=g@(U*e**-.5)@U.conj().T
        y=canonical(g,basis(g))
        if y<best:f,best=g,y
    print(key,best,flush=True);(p/f'minframe{d}.json').write_text(json.dumps(np.stack([f.real,f.imag],axis=-1).tolist()))
if __name__=='__main__':
 run(3,'opordinary3');run(4,'random-4-13-2')
