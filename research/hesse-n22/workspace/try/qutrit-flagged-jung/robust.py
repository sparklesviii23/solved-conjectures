from exchange import *
import exchange
def edge(n=30000,seed=1):
    g=np.random.default_rng(seed)
    t=g.uniform(1,5.3,n)
    e=g.uniform(0,.82,n)*np.where(g.random(n)>.4,.45,1)
    a=np.cos(t);b=np.sin(t)
    def get(s):
        d=np.sqrt(1-s*s)
        z=s*d/np.maximum(1.e-6,-d*a-s*e*b)
        val=p*p*d*d+q*q*s*s-v*v+A*e*e/(1-e*e)+q*q*(2*z*(s*a-e*d*b)+z*z*(1-e*e))
        return z,val
    l=np.full_like(e,smin);h=np.full_like(e,smax)
    m=np.where(get(h)[1]<0,h,.7)
    for it in range(44):
        t=(l+m)/2
        ok=get(t)[1]<=0
        m=np.where(ok,t,m);l=np.where(ok,l,t)
    z,val=get(m)
    return np.stack([m,z,e,a,b],axis=-1)[(val<1e-10)&(z<13)]
def rim(R,r,opt):
    new=[]
    def pack(U):
        s,z,e,th=U
        return [s,z,e,np.cos(th),np.sin(th)]
    def f(U):
        return quick(pack(U),r,*opt)
    for t in R:
        s,z,e,a,b=t;th=np.arctan2(b,a)
        X=[s,z,e,th];sc=min(1.,.04+z*z+e*e)
        def con(x):
            s,z,e,a,b=pack(x);d=np.sqrt(1-s*s)
            val=p*p*d*d+q*q*s*s-v*v+A*e*e/(1-e*e)+q*q*(2*z*(s*a-e*d*b)+z*z*(1-e*e))
            m=2*p*q*(s*d+d*z*a+s*z*e*b)
            return np.array([-val+m,-val-m])/sc
        ans=minimize(f,X,method='SLSQP',bounds=[(smin,smax),(.012,12.9),(-.831,.831),(-5,5)],
                     constraints=[dict(type='ineq',fun=con)],options={'maxiter':55,'ftol':1.e-11})
        if min(con(ans.x))>-1.e-10:new.append(pack(ans.x))
        else:new.append(t)
    return np.array(new)
def double(R,r,opt):return np.vstack([tighten(R,r,opt),rim(R,r,opt)])
exchange.tighten=double
if __name__=='__main__':
    n,L,md=sys.argv[1:4];opt=int(n),float(L),md
    iterate(opt,np.vstack([seeds(4000),edge(10000)]))
