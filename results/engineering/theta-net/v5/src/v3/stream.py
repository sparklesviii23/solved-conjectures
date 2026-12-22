# (c) 2026 Vlad-Andrei Pomirleanu
"""Forward and reverse row sweeps. Only short feature banks survive a sweep."""
import numpy as np
import mlx.core as mx
from schur.runtime import fp
from schur import guards
from seal import ensure
from .windows import spans,arr,read,statefn,compact_pass,near_pass,subdomains
from .global_rows import global_pass
from .geometry import DET,DIRECT
from .operator import loss
class Stream:
    def __init__(self,l,width):
        self.l=l;self.n=l.n;self.name=l.name
        self.fixed=l.name==DET;self.direct=l.name==DIRECT
        ensure(64<=width<=4096 and width%64==0,'Tile size')
        self.width=width
        guards.reserve(l.n*1776+100000000)
        self.y=fp(np.c_[l.xyz,l.k])
        self.q=l.q[:,None]
        self.d=np.zeros((l.n,64),'f');self.t=np.zeros((l.n,47),'f')
        self.d[:,0]=1.;self.d[:,1]=(l.k-.08)*20.;self.d[:,2]=l.z*(1./16)
        self.cut=np.empty((l.n,16),'f')
        self.dk=np.empty((l.n,3),'f')
        if self.direct:self.basis=np.empty((l.n,3,24),'f')
    def panels(self):
        for part in (near_pass,compact_pass,global_pass,subdomains):
            part(self,'base')
            guards.charge()
    def forward(self,w):
        primal,direct,_,_=statefn(self.name)
        self.panels()
        self.a=np.empty_like(self.t)
        self.h=np.empty_like(self.d) if not self.direct else None
        self.pred=np.empty((self.n,4),'f')
        for b in spans(self.n,self.width):
            if self.direct:
                self.a[b],self.pred[b,1:]=read(*direct(w,arr(self.d[b]),arr(self.basis[b]),arr(self.q[b])))
            else:
                self.a[b],self.h[b]=read(*primal(w,arr(self.d[b]),arr(self.t[b]),arr(self.q[b])))
        self.other=np.zeros_like(self.t)
        if not self.direct:
            self.g=np.zeros_like(self.y)
            self.g[:,3]=self.h[:,1]*20.
            self.gc=np.zeros_like(self.cut)
        for part in (compact_pass,global_pass,subdomains,near_pass):
            part(self,'adjoint')
            guards.charge()
        for b in spans(self.n,self.width):
            self.pred[b,0]=fp(.5*mx.sum(arr(self.a[b])*arr(self.t[b])+arr(self.other[b]),axis=1))
            if not self.direct:self.pred[b,1:]=-self.g[b,:3]-self.g[b,3:]*self.dk[b]
        if not self.direct:del self.g,self.gc
        del self.h,self.a,self.other
        ensure(np.isfinite(self.pred).all(),'Streamed force')
        return self.pred
    def backward(self,w,goal):
        error=self.pred-goal
        value=float(np.mean(error[:,0].astype('d')**2)+12.*np.mean(error[:,1:].astype('d')**2))
        self.bu=fp(error[:,:1]*np.float32(2./self.n))
        bf=fp(error[:,1:]*np.float32(8./self.n))
        if self.direct:
            self.dy=np.zeros_like(self.y)
        else:
            self.dy=fp(np.c_[-bf,-np.sum(bf*self.dk,axis=1)])
        self.dd=np.zeros_like(self.d)
        self.dd[:,1]=20.*self.dy[:,3]
        self.dt=np.zeros_like(self.t);self.dcut=np.empty_like(self.cut)
        for part in (near_pass,compact_pass,global_pass,subdomains):
            part(self,'tangent')
            guards.charge()
        _,_,hessian,polar=statefn(self.name)
        typ=np.int64 if self.fixed else np.float64
        total={k:np.zeros(v.shape,typ) for k,v in w.items()}
        scale=2.**48
        bounds=0
        # The four wide products use two 2048-row submatrices in a full 4096-row tile.
        for b in spans(self.n,min(self.width,2048)):
            q=arr(self.q[b]);t=arr(self.t[b])
            a=.5*(t*arr(self.bu[b])+q*arr(self.dt[b]))
            if self.direct:
                g=polar(w,arr(self.d[b]),arr(self.basis[b]),q,a,arr(bf[b]))
            else:g=hessian(w,arr(self.d[b]),t,q,arr(self.dd[b]),a)
            mx.eval(g)
            if self.fixed:
                bound=max(np.max(np.abs(np.asarray(t))) for t in g.values())
                bounds+=float(bound)*scale+1
                ensure(bounds<2**62,'Gradient grid range')
            for k,v in g.items():
                a=np.asarray(v)
                if self.fixed:total[k]+=np.rint(a.astype('d')*scale).astype(np.int64)
                else:total[k]+=a
        gradient={k:mx.array((v/scale if self.fixed else v).astype('f')) for k,v in total.items()}
        return mx.array(value,dtype=mx.float32),gradient
def streamed(l,w,target=None,width=4096):
    s=Stream(l,width)
    out=s.forward(w)
    if target is None:return l.restore(out)
    return s.backward(w,l.target(target))
