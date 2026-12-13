from sample import *
def data(N):
 rng=np.random.default_rng(42)
 for scale in [None,.5,.005,.00005]:
    if scale is None:
        U=rng.uniform(3.1,9,N)
        w=rng.uniform(0,(U-3)**2/(12*U))
        e=rng.uniform(0,1,N)
    else:
        U=T+rng.normal(size=N)*scale
        w=w0+rng.normal(size=N)*scale*.2
        e=.25+rng.normal(size=N)*scale*.3
    d,s,c,l,t,*_=pars(U,w,e)
    h2=np.minimum(np.minimum((1-e)**2-d,e**2),e**2-(d-.25+s)**2/(4*np.maximum(c,1.e-10)))
    ok=(e>=0)&(e<=1)&(h2>=0)&(c>=0)&(c<=1)&(U>=3)&(U<=9)&(w>=0)&(w<=(U-3)**2/(12*U))
    for h in [0*h2,h2,h2*rng.uniform(size=N)]:
        X=np.array([e+np.sqrt(abs(h)),e-np.sqrt(abs(h)),c])[:,ok]
        tt=0
        for i in range(3):
            x,y,z=np.roll(X,i,axis=0)
            tt+=np.column_stack(values(U[ok],w[ok],(x+y)/2,((x-y)/2)**2))
        yield np.column_stack((tt[:,:2]/3,np.var(X,axis=0),tt[:,5:]/3,U[ok],w[ok],X.T))
if __name__=='__main__':
 t=np.vstack(list(data(30000)))
 for lam in [0,.5,1,2,-1]:
    y=t[:,0]+lam*t[:,1] if lam>=0 else t[:,1]
    X=t[:,2:5]
    z=X.sum(1)
    for k in [.05,.125,.25]:
        p=linprog([1/3,k,1],-X/z[:,None],-y/z,bounds=(0,None),method='highs')
        print(lam,k,np.round(p.x,6),p.fun)
    print(t[p.ineqlin.marginals<0,5:].round(5))
