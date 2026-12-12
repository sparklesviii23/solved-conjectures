from weights import *
import numpy as np
from scipy.optimize import linprog
def fit(n,t,gamma,r):
    lo=(1-r)/n;hi=min((1+r)/n,1/3)
    p,q,x,b=np.meshgrid(np.linspace(lo,hi,3),np.linspace(lo,hi,3),np.array([np.linspace(i/4,(i+1)/4,5) for i in range(4)]).ravel(),[0,1],indexing='ij')
    a=np.stack(row(n,t,gamma,p,q,x,b*(1-x),1.),axis=-1).reshape(3,3,4,5,2,7)
    for i,d in [(0,2),(1,2),(3,4)]:
        a=np.moveaxis(np.tensordot(np.array(transform(d),float),a,axes=(1,i)),0,i)
    A=a.reshape(-1,7)
    res=linprog([0]*6+[-1],np.c_[-A[:,1:],np.ones(len(A))],A[:,0],bounds=(None,None))
    if res.success:return res.x[-1],res.x[:-1]
    return -100,None
if __name__=='__main__':
    data={};s=2**44
    for n in range(4,10):
        t=read(n);gamma=float(verify(t,n))/s;t=np.array(t[:29],float)/s
        l,h=0,10000
        while h-l>1:
            m=(l+h)//2;v,z=fit(n,t,gamma,m/10000)
            if v>1e-8:l=m
            else:h=m
        m=int(.99*l);v,z=fit(n,t,gamma,m/10000)
        data[n]=[m]+[round(float(a)*s) for a in z]
        print(n,l,m,v,'full interval LP',fit(n,t,gamma,1)[0],flush=True)
    (HERE/'radii.json').write_text(json.dumps(data,indent=2)+'\n')
