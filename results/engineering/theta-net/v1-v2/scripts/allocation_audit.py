# (c) 2026 Vlad-Andrei Pomirleanu
"""Observe the shapes of named arrays in the sparse path during qualification."""

import sys
import math
from collections import defaultdict
import numpy as np


MODULES = frozenset("theta."+s for s in (
    "sparse_origami","plaquette_v2","partition","ensemble","fast_prep","geometry_rows",
    "multigrid","streaming","sheaf","trunk","spectral"))
REQUIRED = {
    "nystrom.block":(32,32),
    "nystrom.gram":(32,None),
    "project_band.band":(2,None),
    "project_band.delta":(None,16,3),
    "collapse.diff":(4,None,16,3),
    "collapse.phase":(4,None,16),
    "collapse.x":(4,None,3),
}


def required(n):
    return {k:[n if s is None else s for s in v] for k,v in REQUIRED.items()}


class Shapes:
    def __init__(self,o,n):
        self.n = n
        self.types = (np.ndarray,o.xp.Tensor if o.is_torch else o.xp.array)
        self.seen = defaultdict(set)
        self.witness = {}
        self.maxima = {}
        self.previous = None

    def observe(self,module,name,shape):
        if sum(d>=self.n for d in shape)>1:
            raise ArithmeticError("Two order dimensions at "+module+"."+name)
        if name in REQUIRED:
            self.witness[name] = list(shape)
        if shape not in self.seen[module]:
            self.seen[module].add(shape)
            if module not in self.maxima or math.prod(shape)>math.prod(self.maxima[module]):
                self.maxima[module] = list(shape)

    def visit(self,frame,event,arg):
        if event in ("line","return"):
            module = frame.f_globals["__name__"]
            fn = frame.f_code.co_name
            for key,entry in frame.f_locals.items():
                if isinstance(entry,self.types):
                    self.observe(module,fn+"."+key,tuple(entry.shape))
            if isinstance(arg,self.types):
                self.observe(module,fn+".result",tuple(arg.shape))
        return self.visit

    def trace(self,frame,event,arg):
        if event=="call" and frame.f_globals.get("__name__") in MODULES:
            return self.visit

    def __enter__(self):
        self.previous = sys.gettrace()
        sys.settrace(self.trace)
        return self

    def __exit__(self,typ,value,trace):
        sys.settrace(self.previous)

    def result(self):
        if self.witness!=required(self.n):
            raise ArithmeticError("Incomplete intermediate geometry trace")
        return dict(order=self.n,witness=self.witness,largest=self.maxima,
                    observed={m:len(s) for m,s in self.seen.items()})

