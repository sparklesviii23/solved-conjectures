"""Search the entire four-qubit-ray sharp-flag stratum using the full hull SDP."""
from landscape import *
def run():
    rng=np.random.default_rng(682);solve=setup(5,False);records=[]
    for start in range(10):
        raw=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))
        f=np.zeros((5,3),complex);f[-1,-1]=1;f[:4,:2]=np.linalg.qr(raw)[0]
        hist=[]
        for it in range(75):
            v,W=solve(f);hist.append(v)
            T=v*W[:4,:2,:2]+(1-v)*W[:4].trace(axis1=1,axis2=2).real[:,None,None]*np.eye(2)/3
            r=f[:4,:2];g=np.einsum('nij,nj->ni',T,r)
            g-=r@((r.conj().T@g+g.conj().T@r)/2)
            step=1.;old=sum(np.vdot(x,t@x).real for x,t in zip(r,T))
            while step>1e-6:
                u,_,vh=np.linalg.svd(r+step*g,full_matrices=False);cand=u@vh
                if sum(np.vdot(x,t@x).real for x,t in zip(cand,T))>old+1e-12:break
                step/=2
            if step<=1e-6 or it==74:break
            f[:4,:2]=cand
        records.append(dict(history=hist,frame_real=f.real.tolist(),frame_imag=f.imag.tolist(),c=(abs(f)**2).sum(1).tolist()))
        Path(__file__).with_name('flag_scout.json').write_text(json.dumps(records))
        print(start,hist[-1],flush=True)
if __name__=='__main__':run()
