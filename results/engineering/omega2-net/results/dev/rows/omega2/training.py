# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega.model import count
from omega2.model import initialize,preprocess,forward
from omega2.loss import loss,prior
from omega2.graphs import GraphBank

class Trainer:
    def __init__(self,o,task,seed,train,record=True):
        self.o,self.task=o,task
        self.bias=prior(train)
        self.w=o.convert(initialize(seed))
        self.params=count(self.w)
        self.replays=0
        self.step=0
        self.flags={}
        self.bank=None
        if o.is_torch:
            for v in self.w.values():v.requires_grad_(True)
            self.opt=o.xp.optim.Adam(list(self.w.values()),lr=.001,fused=True if o.device=="cuda" else None)
            self.ema=self.snapshot()
            if record and o.device=="cuda":self.bank=GraphBank(o,self.w,self.bias)
        else:
            self.opt=tuple({k:v*0 for k,v in self.w.items()} for _ in range(2))
            self.ema=dict(self.w)

    def batch(self,e):
        return preprocess(self.o,e,self.task,pad=self.flags.get('pad',True),schur=self.flags.get('schur',True))

    def predict(self,b):
        flags={k:v for k,v in self.flags.items() if k in ('sink','chiral','sheets')}
        if self.o.is_torch:
            with self.o.xp.no_grad():
                return forward(self.o,self.w,b,self.bias,False,**flags)
        return forward(self.o,self.w,b,self.bias,False,**flags)

    def update(self,b,y,lr):
        o=self.o
        self.step+=1
        rate=1-min(.998,self.step/(self.step+9))
        if o.is_torch:
            params=list(self.w.values())
            self.opt.param_groups[0]['lr']=lr
            self.opt.zero_grad(set_to_none=True)
            if self.bank is not None:
                obj,derivatives=self.bank.step(b,y)
                for x,g in zip(params,derivatives,strict=True):x.grad=g
                self.replays+=1
            else:
                obj=loss(o,b,forward(o,self.w,b,self.bias,True),y)
                obj.backward()
            o.xp.nn.utils.clip_grad_norm_(params,1.,error_if_nonfinite=True)
            self.opt.step()
            o.xp._foreach_lerp_(list(self.ema.values()),[x.detach() for x in params],rate)
            return obj.detach()
        def f(w):
            return loss(o,b,forward(o,w,b,self.bias,True),y)
        value,g=o.xp.value_and_grad(f)(self.w)
        norm=o.xp.sqrt(sum((gi*gi).sum() for gi in g.values()))
        alpha=1/o.clip(norm+1e-6,1.,1e30)
        m,v=self.opt
        t=self.step
        for k,wi in self.w.items():
            gi=g[k]*alpha
            m[k]=.9*m[k]+.1*gi
            v[k]=.999*v[k]+.001*gi*gi
            self.w[k]=wi-lr*(m[k]/(1-.9**t))/(o.xp.sqrt(v[k]/(1-.999**t))+1e-8)
            self.ema[k]=self.ema[k]+rate*(self.w[k]-self.ema[k])
        o.xp.eval(self.w,m,v,self.ema)
        o.finite(value,norm,self.w)
        return value

    def snapshot(self,ema=False):
        source=self.ema if ema else self.w
        if self.o.is_torch:return {k:v.detach().clone() for k,v in source.items()}
        return dict(source)

    def restore(self,state):
        if self.o.is_torch:
            with self.o.xp.no_grad():
                for k,v in state.items():self.w[k].copy_(v)
        else:self.w=dict(state)

