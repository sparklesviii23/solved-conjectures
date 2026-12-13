from volume import *
def phase(t):
    omega=np.exp(2j*np.pi/3)
    return np.array([np.roll([0,1,-np.exp(1j*t)*omega**j],k)/np.sqrt(2) for k in range(3) for j in range(3)])
def fixed(r,u,e):
    n=len(r)
    J=triples(n)
    p=probs(r,u,e)
    m=np.bincount(J.ravel(),weights=p.repeat(3),minlength=n)
    L,d,R=np.linalg.svd(r[J])
    U=L@R
    F=P(U)*p[:,None,None,None]
    B=np.zeros((n,3,3),complex)
    np.add.at(B,J.ravel(),F.reshape(-1,3,3))
    B/=m[:,None,None]
    C=comp(r)
    T=star(C)@B@C
    w=np.linalg.eigvalsh(T)
    return 1-3*np.max(w),1-1.5*np.sum(w.sum(axis=1)*m)/3,w
def check():
    u=np.full(9,1./3)
    for t in [.0,.001,.01,.04,.08,.15,.25,np.pi/9]:
        r=phase(t)
        for e in [1,1.3,1.5,2,2.5,3,4]:
            x,y,z=fixed(r,u,e)
            h=stress(r,u,probs(r,u,e))[0]
            print("phase",round(t,7),"power",e,"polar",round(x,10),"game",round(h,10),"isotropic",round(y,10),flush=True)
if __name__=="__main__":check()
