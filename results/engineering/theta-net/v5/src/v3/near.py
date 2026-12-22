# (c) 2026 Vlad-Andrei Pomirleanu
"""Regular local geometry from observed coordinates and screening."""
import mlx.core as mx
from .red import take,accum

def fit_gradient(d,k,mask):
    # Positive diagonal loading bounds the inverse on planar neighborhoods.
    d2=mx.sum(d*d,axis=2)
    w=mask/(.25+d2)
    a,b,c=d[:,:,0],d[:,:,1],d[:,:,2]
    def dot(u,v):return mx.sum((u*v)*w,axis=1)
    aa=dot(a,a)+.0001;bb=dot(b,b)+.0001;cc=dot(c,c)+.0001
    ab=dot(a,b);ac=dot(a,c);bc=dot(b,c)
    u=dot(a,k);v=dot(b,k);t=dot(c,k)
    i=bb*cc-bc*bc;j=ac*bc-ab*cc;l=ab*bc-ac*bb
    m=aa*cc-ac*ac;n=ab*ac-aa*bc;p=aa*bb-ab*ab
    det=aa*i+ab*j+ac*l
    return mx.stack([i*u+j*v+l*t,j*u+m*v+n*t,l*u+n*v+p*t],axis=1)/det[:,None]

def cutoff(d2,short):
    r=mx.sqrt(d2+1.e-12)
    if short:return (mx.arange(16)[None,:]<15).astype(mx.float32)+r*0.
    z=r/mx.maximum(r[:,15:16],1.e-6)
    u=mx.minimum(1.,mx.maximum(0.,(z-.70)/.30))
    s=.5*(1.+mx.cos(3.141592653589793*u))
    return mx.where(z>=1.,0.,s)
def basis(d2,kij,cut):
    r=mx.sqrt(d2[:,:,None]+mx.array([.0625,.16,.64,2.56]))
    alpha=mx.array([0.,.05,.10,.25,0.])
    beta=mx.array([0.,0.,0.,0.,1.])
    rates=alpha+beta*kij[:,:,None]
    y=mx.exp(-r[:,:,:,None]*rates[:,:,None,:])/r[:,:,:,None]
    shells=mx.exp(-d2[:,:,None]*mx.array([1.,.25,.0625,.015625]))
    return mx.concatenate([y.reshape(len(d2),16,20),shells],axis=2)*cut[:,:,None]

def geometry(y,ids,short=False):
    a=take(y,ids)-y[:,None]
    d=a[:,:,:3]
    d2=mx.sum(d*d,axis=-1)
    cut=cutoff(d2,short)
    phi=basis(d2,y[:,3:4]+.5*a[:,:,3],cut)
    vec=mx.swapaxes(d,1,2)@phi[:,:,4:20:5]
    return mx.sum(phi,axis=1)/16.,vec/16.,phi,cut
def symmetric(phi,ids,source):
    v=source[:,None,:]
    return .5*(mx.sum(phi*take(source,ids),axis=1)+accum(phi*v,ids))
def gradient(y,ids,short):
    d=take(y,ids)-y[:,None,:]
    mask=mx.ones_like(d[:,:,0])
    if short:mask=mask*(mx.arange(16)<15)[None,:]
    return fit_gradient(d[:,:,:3],d[:,:,3],mask)
def force_basis(y,ids,phi,q):
    d=(y[:,None,:3]-take(y[:,:3],ids))
    a=phi*take(q[:,None],ids)
    return mx.swapaxes(d,1,2)@a
