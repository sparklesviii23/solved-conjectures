from resplit import *
from scipy.optimize import minimize
def norm(E):
    return np.linalg.svd(E,compute_uv=False)[0]
def choose(A,R,i,j,RNG,nruns=2):
    g=g4 if i==j else g5
    C=A-col(tr(A))*g*I
    price=max(tr(A))/cap
    def evalz(p,details=False):
        u=p[:9].reshape(3,3)+1j*p[9:18].reshape(3,3)
        E=u/max(1.,norm(u))
        T=I+np.sqrt(g)*E
        M=T@R@adj(T)
        h=1/max(np.linalg.eigvalsh(M))
        residual=(1-g)*tr(M)-abs(np.trace(T@R))**2/tr(R)
        assert residual<=1.e-10
        b=min(1.,max(0.,p[18]))
        r=b*h
        S=I-r*M
        value=ct(C[j],S)+captrace(C[i]-C[j],S)+price*r*residual
        if details:return value,i,j,E,r
        return value
    best=None
    for init in [np.r_[np.zeros(18),1.]]+[np.r_[RNG.normal(size=18),1.]for _ in range(nruns-1)]:
        opt=minimize(evalz,init,method='BFGS',options={'gtol':3.e-7,'maxiter':55})
        z=evalz(opt.x,True)
        if best is None or z[0]<best[0]:best=z
        if z[0]<-1.e-6:break
    return best
def run():
    d=np.load('rows.npz')
    ix=np.flatnonzero(d["vals"]<-1.e-8)
    hits=0;rng=np.random.default_rng(433)
    J=[]
    for i in ix:
        a,r=data(d['rows'][i],d['cost'][i])
        w=best(a,r)
        if w[0]<-1.e-8:continue
        L=[]
        p=tr(a)
        for j,k in [(w[1],w[2])]+[(j,k) for j in range(3)for k in range(j+1) if (j,k)!=w[1:3]]:
            z=choose(a,r,j,k,rng)
            L.append(z)
            if z[0]<-1.e-6:break
        q=min(L,key=lambda z:z[0])
        print(i,round(d['vals'][i],8),round(w[0],8),round(q[0],8),q[1],q[2],round(q[4],7),flush=True)
        J.append([i,q[0],q[1],q[2],q[4],*q[3].real.ravel(),*q[3].imag.ravel()])
        hits+=q[0]<-1.e-8
    print("extra screened",hits,"of",len(J))
    np.savez("tilted.npz",data=J)
if __name__=="__main__":run()
