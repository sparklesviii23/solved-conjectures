# (c) 2026 Vlad-Andrei Pomirleanu
"""A four-sheet fold with no dense word table. Energy includes the cell exclusions."""
from functools import lru_cache
import ctypes as ct
import numpy as np
from .partition import _inside
from .hankel import density
from .folded import NATIVE

@lru_cache(None)
def kernels():
    lib=ct.CDLL(str(NATIVE/"ribbon.dylib"))
    p=ct.c_void_p
    i=ct.c_int
    lib.ribbon_seed3.argtypes=[i]+[p]*4
    lib.ribbon_sheets3.argtypes=[i]+[p]*8
    cell=ct.CDLL(str(NATIVE/"cells.dylib"))
    cell.exclude_v2.argtypes=[i,i,p,ct.c_float,ct.c_float,p,p,p,p]
    return lib,cell

def fold(section,solver,x):
    n=len(x)
    symbols=np.ascontiguousarray(x,dtype="u1")
    if n<=300 or n!=section.n or symbols.shape!=(n,) or symbols.max()>3: raise ValueError("Ribbon section")
    h,bands=density(symbols)
    q=_inside(symbols,hankel=h)
    mate=q.mates
    lib,cell=kernels()
    pos=np.empty((n,3),"f")
    if lib.ribbon_seed3(n,*(v.ctypes.data for v in (symbols,mate,bands,pos))):raise ValueError("Loop seed")
    section.prepare(word=(pos,symbols,mate))
    out=section.forward(solver)
    sheets=np.empty((4,n,3),'f')
    energy=np.empty(4,'d')
    dipoles=np.empty((3,2),'i')
    if lib.ribbon_sheets3(n,*(v.ctypes.data for v in (symbols,mate,bands,pos,out,sheets,energy,dipoles))):
        raise ArithmeticError("Sheet lift")
    correction=np.empty_like(sheets)
    contacts=np.empty(4,'f')
    stats=np.empty((4,2),'i')
    if cell.exclude_v2(n,4,sheets.ctypes.data,3.2,.26,None,correction.ctypes.data,contacts.ctypes.data,stats.ctypes.data):
        raise ArithmeticError("Cell exclusion")
    energy+=contacts
    sheets+=correction
    if not np.isfinite(energy).all() or not np.isfinite(sheets).all():raise ArithmeticError("Nonfinite sheet")
    return dict(X=sheets[energy.argmin()],sheets=sheets,E=energy,mates=mate,pairs=dipoles,collisions=stats)
