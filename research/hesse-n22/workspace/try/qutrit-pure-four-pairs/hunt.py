from allcap import *
from scipy.optimize import minimize
import sys
def params(x,m):
    if m in ['unit','partial','pair']:
        a,b,c,d=x[:4]
        z=np.r_[a,b+1j*c,d+1j*x[4]]
        B=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],complex)*.5
        f=np.ones(4)*.5
        if m=='partial':
            f=normalize(np.r_[1,x[5:8]])
            u=normalize(f+np.ones(4)*.5)
            B=(np.eye(4)-2*P(u))@B
        u,s,w=np.linalg.svd(z[:,None])
        return np.c_[B@u[:,1:],f]
    X=x[:8].reshape(4,2)+1j*x[8:16].reshape(4,2)
    if m=='equal':
        f=np.ones(4)*.5
    else:f=normalize(np.r_[1,x[16:19]])
    H=X-f[:,None]*(f@X)[None,:]
    U,s,V=np.linalg.svd(H,full_matrices=False)
    A=U[:,:2]*(np.minimum(1,s) if m!='edge' else [1,min(1,abs(x[19]))])
    return np.c_[A,f]
def hunt(m):
    def fun(x):
        V=params(x,m);r=normalize(V)
        q=max(abs(r[:,2])**2)
        if q>.637415:return q-.637415
        return -cap(r,steps=6,include=m!='pair')[:,0].min()
    d=dict(unit=5,partial=8,pair=5,equal=16,base=19,edge=20)[m]
    bounds=[(-1,1)]*min(d,16)
    if m=='partial':bounds=bounds[:5]+[(.2,2.)]*3
    if d>16:bounds+=[(.1,2.)]*3
    if d==20:bounds+=[(.01,1)]
    z=differential_evolution(fun,bounds=bounds,maxiter=90,popsize=5,tol=1.e-5,seed=434,polish=False)
    print(m,-z.fun,z.x,flush=True)
    res=minimize(fun,z.x,method='Nelder-Mead',options={'maxiter':600})
    V=params(res.x,m);r=normalize(V)
    print("best",-res.fun,res.x,norm(V)**2,flush=True)
    print("x",abs(r[:,2])**2,"G",abs(r@r.conj().T)**2)
    print(cap(r,30))
    np.save(m+'.npy',V)
if __name__=='__main__':hunt(sys.argv[1])
