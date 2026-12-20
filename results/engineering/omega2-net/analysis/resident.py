# (c) 2026 Vlad-Andrei Pomirleanu
"""Retain only immutable training observations in system memory between updates."""
from omega2.training import Trainer
import runpy

original=Trainer.__init__
prepare=Trainer.batch

def transfer(x,device):
    if isinstance(x,tuple):return tuple(transfer(v,device) for v in x)
    if isinstance(x,dict):return {k:transfer(v,device) for k,v in x.items()}
    if hasattr(x,"detach"):return x.detach().to(device,copy=True)
    return x

def init(self,o,task,seed,train,record=True):
    original(self,o,task,seed,train,record)
    self.training_ids={id(e) for e in train}
    self.host={}

def batch(self,e):
    key=id(e)
    if key not in self.training_ids or self.flags:return prepare(self,e)
    if key not in self.host:
        data=prepare(self,e)
        self.host[key]=transfer(data,"cpu")
        return data
    return transfer(self.host[key],self.o.device)

if __name__=="__main__":
    Trainer.__init__=init
    Trainer.batch=batch
    runpy.run_module("omega2.benchmark",run_name="__main__")

