# (c) 2026 Vlad-Andrei Pomirleanu
"""Rank merges, latent segmentations, fixed spans and surprisal routing."""
import ctypes as C
from pathlib import Path
from functools import lru_cache
import numpy as np
from common import ptr
from codec import lib, P, I, words

NAMES=("BPE-ByteLevel","Unigram-LM","FixedPatch-K","EntropyPatch-BLT","Θ-Tok","VQ-FSQ")
SHORT=("bpe","unigram","fixed","entropy","theta","fsq")
COLS=12

@lru_cache(maxsize=1)
def runtime():
    a=lib()
    for name,res,args in (("fit",P,[I,I,P,I,C.c_char_p,I]),("destroy",None,[P]),
                          ("measure",I,[P,P,I,I,P]),("segment",I,[P,P,I,P,P]),
                          ("context",I,[P,P,I,P,I]),("batch_last",I,[P,P,I,I,P])):
        f=getattr(a,"tk_"+name)
        f.argtypes,f.restype=args,res
    return a

class Model:
    def __init__(self,kind,train=b"00",span=8,path=None,load=False):
        if kind not in range(6) or not 2<=span<=32:
            raise ValueError("Method")
        v,n,d=words(train)
        self.kind=kind
        self.name=NAMES[kind]
        self.path=Path(path) if path else None
        if d!=1 or v.itemsize!=1 or (not load and self.path and self.path.exists()):
            raise ValueError("Training stream or path")
        self.lib=runtime()
        self.p=self.lib.tk_fit(kind,span,ptr(v),n,str(path).encode() if path else None,int(load))
        if not self.p:
            raise ValueError("Vocabulary state")

    def __del__(self):
        if getattr(self,"p",None):
            self.lib.tk_destroy(self.p)
            self.p=None

    def segment(self,raw):
        v,n,d=words(raw)
        if v.itemsize!=1 or d!=1:
            raise ValueError("Byte stream")
        ix=np.empty(n+1,"u4")
        ids=np.empty(n,"u4")
        m=self.lib.tk_segment(self.p,ptr(v),n,ptr(ix),ptr(ids))
        if m<0:
            raise ArithmeticError("Segmentation")
        return ix[:m+1].copy(),ids[:m].copy()

    def features(self,raw,last=False):
        v,n,d=words(raw)
        if v.itemsize!=1 or d!=1:
            raise ValueError("Byte stream")
        m=np.empty((1 if last else n+1,COLS),"u2")
        if self.lib.tk_context(self.p,ptr(v),n,ptr(m),int(last)):
            raise ArithmeticError("Context")
        return m

    def final(self,batch):
        x=np.ascontiguousarray(batch,"u1")
        rows,n=x.shape
        m=np.empty((rows,COLS),"u2")
        if self.lib.tk_batch_last(self.p,ptr(x),n,rows,ptr(m)):
            raise ArithmeticError("Batched context")
        return m

    def measure(self,x,n):
        v,k,d=words(x)
        if v.itemsize!=1 or d!=1:
            raise ValueError("Byte stream")
        stats=np.empty(7,"d")
        if self.lib.tk_measure(self.p,ptr(v),k,n,ptr(stats)):
            raise ArithmeticError("Inverse")
        return stats
