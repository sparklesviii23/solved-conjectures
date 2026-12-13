"""Search the equal-radius, common horizontal line, commuting-axis face."""
import numpy as np
from scipy.optimize import minimize
import sys
V=.79313;alpha=(1-V)/3
def mix(n):
    v=np.eye(n)
    return np.array([*v,*[v[i]+sg*v[j] for i in range(n) for j in range(i) for sg in (-1,1)]])
def make(z):
    C=z[:135].reshape(5,27)[:,:21].reshape(5,7,3)
    P=mix(8)
    M=-np.einsum('ki,lk,kj->lij',P,z[135:327].reshape(3,64),P)
    P=mix(3)
    H=-np.einsum('ki,lk,kj->lij',P,z[327:].reshape(12,9),P)
    J=[i-2*j for i in range(3,7)for j in range(i//2+1)]
    def test(v):
        x,r,t,a,l,k=v;b=(1-t)/2-a
        g=np.array([t,a,b,0]);w=2*x/.637415-1
        L=[1.,w]
        for j in range(3):L.append(2*w*L[-1]-L[-2])
        T=[1.,r]
        for j in range(5):T.append(2*r*T[-1]-T[-2])
        q=np.array([t*t,t*a,t*b,a*a,a*b,b*b,0.])
        f=np.array([x-1/3,np.sqrt(x*(1-x))*r,(1-x)/2])
        h=np.concatenate([g,w*g])
        return (2*np.einsum('ijk,i,j,k',C,L,q,f)+np.array([r,.5,T[2]])@(h@M@h)
                +np.array(T)[J]@(g[:3]@H@g[:3]))
    return test
def feasible(v,eps=0.):
    x,r,t,a,l,k=v;b=(1-t)/2-a
    s=a+b;m=alpha-2*b+eps-l
    c=V*s
    q=2*x*(1-x)*(1-r)
    ans=[b,t-l,-m,(t-l)*(-m)-k*k]
    h=a*(1-x)-b-l;j=a*x-b-m
    ans.extend([h,j,h*j-k*k-2*k*a*np.sqrt(x*(1-x)*(1+r)/2)-a*a*x*(1-x)])
    ans.append(c*c-a*a*q)
    for sign,p,d in [(1,s,t),(-1,t,s)]:
        gain=(V+alpha)*d-alpha*p
        u=sign*(a*(1-x)-t)+gain;w=sign*a*x+gain
        ans.extend([u,w,u*w-a*a*x*(1-x),sign*b+gain])
    return np.array(ans)
def run(key,N):
    from features import profile
    z=np.load(key+'.npz')['z']
    f=make(z);rng=np.random.default_rng(16)
    best=1.e6
    xmin=None
    for i in range(N):
        v=np.array([.60431,-.2418,.22325,.3100,.02,-.08])
        if i:
            v[:2]=[rng.uniform(.01,.63),rng.uniform(-1,1)]
            v[2:4]=rng.uniform(.08,.38,2)
        if i<20:
            x,r,t,a,_,_=v;b=(1-t)/2-a
            z0=np.array([t,a,b,0,0,a,b,0,0])
            m=profile((x,x,r,np.sqrt(1-r*r)),5,6,2,1)
            val=z@np.einsum("ijk,j,k->i",m,z0,z0)
            assert abs(f(v)-val)<1.e-7,(v,val,f(v))
        sol=minimize(f,v,method="SLSQP",bounds=[(1.e-6,.637415),(-1,1),(.025,.75),(.001,.5),(-1,1),(-1,1)],constraints=[dict(type='ineq',fun=feasible)],options={'ftol':1.e-12,'maxiter':250})
        if min(feasible(sol.x))< -1.e-8:continue
        if sol.fun<best:
            xmin=sol.x;best=sol.fun
            print("record",i,best,sol.x,flush=True)
    print("minimum",key,best,xmin,feasible(xmin))
if __name__=="__main__":run(sys.argv[1],int(sys.argv[2]))
