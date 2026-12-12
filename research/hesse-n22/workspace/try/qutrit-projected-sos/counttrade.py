"""Finite equal-trace grid for pairwise trading. Floating diagnostic."""
from weights import *
import numpy as np
from scipy.optimize import linprog
def directed(t,p,q,x,y):
    # unmultiplied q(1-p) factor for row, computed even at q=0
    n=9
    c=[t[i]+(2*x-1)*(t[i+9]+(2*x-1)*t[i+18]) for i in range(9)]
    def val(a,b):
        l=[a+b*x-3,a*x+b-3,6*x]
        h=l+[y*z for z in l]+[b*y-3,2*(b-3)*y,2*b*x*y]
        return sum(f*z for f,z in zip(c,h))
    return (1/9-p)*val(8,1)+(1/9-q)*val(1,8)+(1-p-q)*(t[27]*(x-.25)+t[28]*(y-.375)+t[29]*.5)
def table(N):
    P=np.linspace(0,1/3,N)[1:];N-=1
    t=np.array(read(9)[:30],float)/2**44
    t[29]=.00154
    i,j=np.triu_indices(N);p=P[i];q=P[j]
    x=np.linspace(0,1,61)[:,None]*np.minimum(1,(1-3*p)*(1-3*q)/np.maximum(9*p*q,1e-14))
    u=1-x;cap=1.5*np.sqrt(u);m=np.minimum(u,.75*(1+np.sqrt(u))*.5)
    low=np.maximum(0,m-.75*u);high=np.minimum(m,cap-m)
    y=np.stack([m,m,low,high,np.zeros_like(x),.75*u,np.zeros_like(x)])
    z=y[[2,3,0,1,4,6,5]]
    E=directed(t,p,q,x,y)+directed(t,q,p,x,z)
    rows=[];rhs=[];data=[]
    for k,w in enumerate(P):
        a=np.zeros(4*N+2);a[3*k:3*k+3]=[-w*(1-w),-w*(1/3-w),-w/3]
        a[3*N+k]=-8*w;a[-2:]=[1-9*w,w]
        rows.append(a);rhs.append(0)
    rng=np.random.default_rng(42);idx=rng.integers(0,61,len(i));b=np.zeros_like(i)
    for it in range(100):
        for k,(l,r) in enumerate(zip(i,j)):
            a=np.zeros(4*N+2);h=(b[k],idx[k],k)
            a[3*l:3*l+3]+=[1,x[idx[k],k],y[h]]
            a[3*r:3*r+3]+=[1,x[idx[k],k],z[h]]
            a[3*N+l]+=1/q[k];a[3*N+r]+=1/p[k];rows.append(a);rhs.append(E[h]);data.append([p[k],q[k],x[idx[k],k],y[h],z[h]])
        res=linprog(np.r_[np.zeros(4*N+1),-1],rows,rhs,bounds=[(-20,20)]*(4*N)+[(-20,0),(-20,20)])
        a,c,d=res.x[:3*N].reshape(-1,3).T
        D=res.x[3*N:-2];gap=D[i]/q+D[j]/p+a[i]+a[j]+(c[i]+c[j])*x+d[i]*y+d[j]*z-E
        if gap.max()<1e-7:break
        b,idx=np.unravel_index(gap.reshape(-1,len(i)).argmax(axis=0),gap.shape[:-1])
    print('nodes',N,'margin',-res.fun,'violation',gap.max(),'iterations',it+1,flush=True)
    if N==24:
        for i,v in enumerate(-res.ineqlin.marginals[N:]):
            if v>1e-6:print(round(float(v),5),np.round(data[i],4))
if __name__=='__main__':
    for n in (7,13,19,25):table(n)
