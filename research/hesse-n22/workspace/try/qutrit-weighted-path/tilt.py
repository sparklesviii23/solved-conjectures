from scipy.optimize import minimize
import numpy as np
rng=np.random.default_rng(9987)
def frames(y):
    a,b,u,v,t,x=y[:6]
    n=np.exp(1j*np.pi*np.array([0,a,a+b]))
    h=np.array([1,u,v])
    X=n*h+(t+x*1j)
    return X,h
def gaps(y,r):
    X,h=frames(y)
    z=np.exp(2j*np.arcsin(r))
    D=np.abs(X[:,None]-z*X[None,:])**2
    den=h[:,None]+h[None,:]
    return (y[6]**2*den**2-D).ravel()
def minim(r,K=50):
    v=(np.sqrt(3*(1-r*r))+r)/2;best=v
    for _ in range(K):
        a,b=rng.uniform(.25,1,2)
        if a+b<1:a,b=1-b/2,1-a/2
        y=np.r_[a,b,np.exp(rng.normal(size=2)*.6),rng.normal(size=2)*.6,1.]
        p=minimize(lambda y:y[6],y,method='SLSQP',constraints=[dict(type='ineq',fun=lambda y:np.r_[gaps(y,r),y[0]+y[1]-1])],bounds=[(0,1)]*2+[(.01,100)]*2+[(-3,3)]*2+[(.2,1.5)],options=dict(ftol=1.e-12,maxiter=300))
        if p.success and p.fun<best-1.e-7:best=p.fun;arg=p.x
    print('r',r,'nom',v,'actual',best,'delta',best-v,'at',arg if best<v else '',flush=True)
if __name__=="__main__":
    for r in [.02,.04,.06,.072,.08,.10,.12,.15,.2,.22,.26,.29,.32,.38,.45,.48,.5]:minim(r,15)
