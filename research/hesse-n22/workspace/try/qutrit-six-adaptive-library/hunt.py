"""Adversarial six-ray tests. No exact certification is attempted."""
from real import *
from scipy.optimize import differential_evolution
from scipy.linalg import null_space
import os,sys,time
def frame(B):
    U,s,V=np.linalg.svd(B,full_matrices=False)
    W=U@V
    a=norm(W)**2
    assert min(a)>1e-14
    return normalize(W),a
def flagbase(f=.5):
    return n.F.T[[0,1,2,3,4,4]]*np.sqrt(np.array([.5]*4+[f,1-f]))[:,None]
def z3(v):
    u=np.array(v[:3])
    return np.vstack([np.fft.fft(I,axis=0)*np.sqrt(u/3),np.fft.fft(I,axis=0)*np.sqrt((1-u)/3)*np.exp(1j*np.r_[0,v[3:]])])
def family(k):
    if k=='z3':return z3,[(.001,.999)]*3+[(0,2*np.pi)]*2
    if k=='z2':
        def f(v):
            u,vv,xy=v[:3],v[3:6],v[6:9]
            A=np.column_stack([np.ones(3),u*np.exp(1j*np.array([0,*v[9:11]])),vv*np.exp(1j*np.array([0,*v[11:]]))])
            A=A*np.array(xy)[:,None]
            return np.vstack([A,A*[1,1,-1]])
        return f,[(.01,2.5)]*9+[(0,2*np.pi)]*4
    if k=='star':
        def f(v):
            h,r=v[:2]
            B=flagbase(r)
            B[0]=[np.sqrt(h),0,0]
            B[1:4,0]=np.sqrt((1-h)/3)
            B[4:6,[0]]=np.array([v[2],v[3]*np.exp(1j*v[4])])[:,None]
            return B
        return f,[(.05,.95),(.01,.99),(.0001,.6),(.0001,.6),(0,np.pi)]
    if k=='real':return lambda v:np.vstack([I,np.array(v).reshape(3,3)]),[(-2,2)]*9
    B=flagbase(.5) if k[0]=='f' else (list(six())[0][1]/np.sqrt(2) if k[0]=='t' else list(six())[1][1]/np.sqrt(2))
    N=null_space(star(B))
    return lambda v:B+N@np.array(v).view(np.complex128).reshape(3,3),[(-float(k[1:]),float(k[1:]))]*18
def run(k,mode,seed=43):
    f,bounds=family(k)
    t0=time.time()
    best=-1
    errors=0
    def objective(v):
        nonlocal best,errors
        try:
            r,w=frame(f(v))
            x=solve(r,mode)
            if x[-1]>best:
                best=x[-1]
                print(k,mode,'best',best,round(time.time()-t0,2),'sec',flush=True)
                np.savez(f'{k}_{mode}_{seed}.npz',v=v,w=w,r=r,x=x)
            return -x[-1]
        except (RuntimeError,AssertionError,np.linalg.LinAlgError,ValueError):
            errors+=1
            return 10.
    res=differential_evolution(objective,bounds,maxiter=int(os.getenv("IT",60)),popsize=int(os.getenv("POP",5)),
        tol=1.e-6,seed=seed,mutation=(.4,.85),recombination=.75,polish=False)
    print(k,'final',-res.fun,res.nfev,errors,res.x,flush=True)
    r,w=frame(f(res.x))
    print('weights',w,'margins',[solve(r,m)[-1] for m in range(4)],flush=True)
if __name__=='__main__':run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
