from nets import *
import numpy as np
from scipy.optimize import minimize
from math import comb
from scipy.stats import qmc
Y=np.array(net(F(0)))/float(O)
Y[1:]*=-1.
def bern(n,t):return np.array([comb(n,i)*t**i*(1-t)**(n-i)for i in range(n+1)])
def dbern(n,t):
    v=n*bern(n-1,t)
    return np.r_[0,v]-np.r_[v,0]
def products(x):
    y=x[0]
    for v in x[1:]:y=np.multiply.outer(y,v)
    return y.ravel()
@lru_cache(None)
def combined(row):
    x=np.array(row)
    v=[bern(n,t)for n,t in zip(degree,x)]
    s=Y@products(v);G=[]
    for i,(n,t) in enumerate(zip(degree,x)):
        h=v.copy();h[i]=dbern(n,t)
        G.append(Y@products(h))
    G=np.stack(G,axis=1)
    W=1+(4*x[0]/3)**2
    G[0,0]-=s[0]*5*(32*x[0]/9)/W
    G[0]*=100/W**5;s[0]*=100/W**5
    return s,G
def gam(x):return combined(tuple(x))
def target(x):return gam(x)[0][0],gam(x)[1][0]
def go(n,seed):
    best=1.e6
    Z=qmc.Sobol(4,seed=seed).random_base2(n)
    Q=[[.72651648,.23825829,.18676756,.42759603]]
    for x in np.vstack([Q,Z]):
        combined.cache_clear()
        p=minimize(target,x,jac=True,bounds=[(0,1)]*4,method="SLSQP",
                   constraints=[dict(type="ineq",fun=lambda x:gam(x)[0][1:],jac=lambda x:gam(x)[1][1:])],
                   options=dict(ftol=5.e-13,maxiter=300))
        if p.fun<best and gam(p.x)[0][1:].min()>-1.e-9:
            best=p.fun;at=p.x
            print('record',best/100,at,flush=True)
    np.set_printoptions(precision=15)
    print("minimum",best/100,at,gam(at)[0])
if __name__=="__main__":go(*map(int,sys.argv[1:3]))
