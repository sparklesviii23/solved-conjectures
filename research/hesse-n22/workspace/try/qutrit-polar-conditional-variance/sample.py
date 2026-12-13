import numpy as np
from scipy.optimize import linprog
T=3+(1+4*np.cos(np.pi/9))
w0=(T-6)/8
def pars(U,w,e):
 d=U*w*w
 s=2*U*w-U*(U-6)/4
 c=s+.75-2*e
 l=2-2*e
 t=d-1+4*e+c-4*e*e
 g=(U-3)/2
 z=(g-w)**2
 a=(d+l*w+w*w)/z
 b=(2*d*e+w*t)/z
 loss=d*T/9-w*w*(g+l+U*w)**2/z
 rem=d*(U-T)-T*(T-6)/3/(T-2)*(d-3/8)+s/(T-2)+.04*s*s
 return d,s,c,l,t,a,b,loss,rem
_,_,_,_,_,a0,b0,_,_=pars(T,w0,.25)
def values(U,w,e,h2):
 d,s,c,l,t,a,b,loss,rem=pars(U,w,e)
 a-=a0;b-=b0+a0*(e-.25)
 norm=a*a*t*t+b*b*(l*l-4*d)-2*a*b*(l*t-4*e*d)+4*h2*a0*(a0*(d+h2)+a*(2*d-t)+b*l)
 return norm,loss**2,np.stack([(e-.25)**2,h2,(c-.25)**2,rem,s*s],axis=1)
def inputs(N):
 rng=np.random.default_rng(123)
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
    for h in [0*h2,h2]:
        yield np.column_stack(values(U[ok],w[ok],e[ok],h[ok]))
if __name__=='__main__':
 print(T,a0,b0,a0/4-b0)
 table=np.vstack(list(inputs(50000)))
 for v in [0,.5,1,2,-1]:
    y=table[:,0]+v*table[:,1] if v>=0 else table[:,1]
    X=table[:,2:]
    # E D(e-.25)^2=(A+C)/2, E D h2=(A-C)/2, ED(c-.25)^2=A, A<=nu/3
    # EDs² <= nu+3B_M
    z=X.sum(1)
    for k in [.05,.125,.25,.5]:
        p=linprog([1/6,1/6,1/3,k,1],-X/z[:,None],-y/z,bounds=(0,None),method='highs')
        print(v,k,np.round(p.x,5),p.fun)
