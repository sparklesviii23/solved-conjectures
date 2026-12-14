"""Numerical sensitivity of the determinant-weighted bounds."""
import numpy as np
v=(1+4*np.cos(np.pi/9))/6
T=np.sqrt(64/189);C=(1+T/2)/(1+T)**2
def pars(H):
    n=(H**2).sum(-1)
    g=H[..., [1,2,0]]*H[..., [2,0,1]]
    s=g/g.sum(-1,keepdims=True)
    f=(s*s).sum(-1)
    K=H+2*s-1
    K=K/np.linalg.norm(K,axis=-1,keepdims=True)
    kcost=np.sum(H**2*K**2,axis=-1)
    b2=(n-1/3-(K*H).sum(-1)**2).clip(0)
    top=n/3+np.sqrt(np.maximum(0,(np.sum(H**4,axis=-1)-n*n/3)/6))
    return n,f,kcost,b2,top
def estimate(H,u,mom=None):
    n,f,k,b2,top=pars(H)
    F=.75*n+4.5*((n-2*top)*u+(top-k)/72)
    F=np.maximum(F,2*n/3)
    q=.375+22.5*u*u if mom is None else mom
    c=T+C*(q-T*T)
    var=(q-c*c).clip(0)
    L=b2/16
    A=(1-n)*np.sqrt(v+(1-v)*f)
    E=c-.5*np.sqrt(var*L)-.5*L
    return F+A*E-v*v*(1+L)
def grid(size):
    return np.array([[x,y,1-x-y] for x in np.linspace(.00001,.33332,size) for y in np.linspace(x,(1-x)/2,size)])
def show(r,H,u):
    ix=np.unravel_index(np.argmin(r),r.shape)
    print('min',r[ix],H[ix[0]],u[ix[1]],np.mean(r<0))
    n,f,k,b,top=pars(H)
    for x in [.334,.35,.37,.40,.45,.50,.55,.60,.65,.7,.8,.9]:
        ok=np.nonzero(np.abs(n-x)<.005)[0]
        if len(ok):
            key=ok[np.argmin(r[ok].min(axis=1))]
            print(round(n[key],4),np.round(H[key],4),'err',round(r[key].min(),6),'u',round(u[r[key].argmin()],4),'k',round(k[key],4),'b2',round(b[key],4))
if __name__=='__main__':
    H=grid(70); u=np.linspace(5/486,.16,200)
    show(estimate(H[:,None,:],u[None,:]),H,u)
