from oracle import *
from scipy.optimize import differential_evolution
def planes(k,l,a,b,d,e,h):
    """Two regular phase polygons of size k and l and optional common axis."""
    p=1-a/(1-a)-b/(1-b)
    if p< -1.e-10:raise ValueError(p)
    R=[];U=[];A=[]
    for n,t,z,i in [(k,a,d,1),(l,b,e,2)]:
        for j in range(n):
            v=I[0]*np.sqrt(t)+I[i]*(np.sqrt(1-t)*np.exp(2j*np.pi*j/n))
            R.append(v)
            U.append(1/(n*(1-t)))
            A.append((1-z)*(I-P(v)-P(I[3-i]))+z*P(I[3-i]))
    if p>1.e-10:
        R.append(I[0]);U.append(p);A.append(h*P(I[1])+(1-h)*P(I[2]))
    r=np.array(R);u=np.array(U);A=np.array(A)
    assert np.linalg.norm(r.T@(u[:,None]*r.conj())-I)<1.e-8
    return r,u,A
def simple(k,l,a,b,d,e,h):
    r,u,A=planes(k,l,a,b,d,e,h)
    f,T=values(r,u,A,None,'M',2,tol=1.e-10,detail=True)
    print(k,l,a,b,d,e,h,f,'test',summary(A,T),flush=True)
    J,D,raw,z,W,R,S,p=T
    return np.array([raw@((D**(g-2))*(z-ah))/(raw@(D**(g-2))) for g in [1.5,2,2.5]])
def fixed(k,l,a,b,d,e,h,power=2,detail=False,tol=2.e-9):
    r,u,A=planes(k,l,a,b,d,e,h)
    J,D,raw=moments(r,u,power)
    cache={}
    op=instance(True,tol)
    z=[];rows=[]
    for i,T in enumerate(J):
        key=tuple(np.bincount(np.where(T<k,0,np.where(T<k+l,1,2)),minlength=3))
        if key not in cache:
            cache[key]=op.eval(A[T])
        z.append(cache[key][0])
        rows.append(key)
    score=raw@(np.array(z)-ah)/raw.sum()
    if detail:
        for key,(v,w,H)in cache.items():
            f=np.array([i==key for i in rows])
            print(tuple(map(int,key)),'D',D[f][0],'fraction',round(raw[f].sum()/raw.sum(),7),'z',round(v,9),'weights',w.round(5))
    return score
def opt(k,l,delta,exponent,seed=7872,nit=12):
    def val(x):
        a,b,d,e,h=x
        t=a/(1-a)+b/(1-b)
        if t>=1:return 1+10*(t-1)
        try:return -fixed(k,l,a,b,d,e,h,exponent)
        except ArithmeticError:return .5
    def sym(x):
        a,d=x
        return val([a,a,d,d,.5])
    if k==l:
        res=differential_evolution(sym,[(.03,.33333333),(delta,.5)],seed=seed,tol=1.e-5,maxiter=nit,popsize=7,polish=False)
        z=minimize(sym,res.x,bounds=[(.01,1/3),(delta,.5)],method='Nelder-Mead',options={'maxiter':80})
        a,d=z.x
        y=[a,a,d,d,.5]
    else:
        bounds=[(.02,.4),(.02,.4),(delta,.5),(delta,.5),(delta,1-delta)]
        m=max(.275,delta+.005)
        s=differential_evolution(val,bounds,seed=seed,tol=1.e-5,maxiter=nit,popsize=4,polish=False,x0=[1/6,1/3,m,m,m])
        z=minimize(val,s.x,bounds=bounds,method='Nelder-Mead',options={'maxiter':130});y=list(z.x)
    return -z.fun,y
if __name__=="__main__":
    for x in [(2,3,1/6,1/3,.3,.25,.3),(3,3,.25,.25,.3,.3,.5),(3,3,.25,.25,.35,.35,.5),(3,3,.25,.25,.4,.4,.5),(3,3,.27,.27,.3,.3,.5),(3,3,1/3,1/3,.3,.3,.5)]:
        print(simple(*x));print('cached',fixed(*x,detail=True))
