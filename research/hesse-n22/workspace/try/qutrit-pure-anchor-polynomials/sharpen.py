from localize import *
from scipy.optimize import minimize
def alt(sign,x,c=.12):
    f,G,b,C=inputs(sign,x)
    f[pairs.index((2,6)),0]-=c*kernel(sign,x)
    return f,G,b,C
def value(sign,x,c=.12,quiet=True):
    data=alt(sign,x,c)
    W=350
    d,z,R,h=dual(data,W,0.)
    return d
def opt(job):
    sign,x,c=job
    L=.4375
    def score(y):
        a,b,v,w=y
        if not (L<=a<=.5 and L<=b<=.5 and 0<=v<=1 and 0<=w<=1):return 10.
        return value(sign,y,c)
    s=minimize(score,x,method="Nelder-Mead",options={'maxiter':65,'xatol':3.e-4,'fatol':5.e-6})
    return sign,c,s.fun,np.round(s.x,7),kernel(sign,s.x)
if __name__=="__main__":
    jobs=[(-1,(.4492,.4492,.362,.78125),c)for c in [0,.12,.15]]+[(-1,(.453125,.453125,.3125,.78125),.12),(1,(.4376,.4376,.005,.005),.12),(1,(.439,.439,.21,.05),.12)]
    with ProcessPoolExecutor(3)as e:
        for x in e.map(opt,jobs):print(*x,flush=True)
