# (c) 2026 Vlad-Andrei Pomirleanu
import ctypes as C
from functools import lru_cache
import numpy as np
from common import ptr, meter
from codec import lib, words, I, P, Z

@lru_cache(maxsize=1)
def runtime():
    a=lib()
    for name, result, args in (
        ("active",Z,[]), ("error",C.c_char_p,[]), ("metal_starts",I,[P,I,P,P]),
        ("metal_bank",I,[P]), ("mm",I,[P,P,P,I])):
        f=getattr(a, "tk_"+name)
        f.argtypes,f.restype=args,result
    return a

def check(status):
    if status<0:
        raise RuntimeError(runtime().tk_error().decode())
    return status

def bank(gpu=True):
    out=np.empty((256,32),"i4")
    if gpu:
        check(runtime().tk_metal_bank(ptr(out)))
        meter("engine",runtime().tk_active())
    else:
        lib().tk_contractions(ptr(out))
    return out

def compact(x, gather=True):
    x,n,d=words(x)
    if d!=1 or x.itemsize!=1 or n>100_000_000:
        raise ValueError("Byte stream")
    ix=np.empty(n//2+2,"u4")
    data=np.empty(((n//2+1+63)//64,64,64),"u1") if gather else None
    m=check(runtime().tk_metal_starts(ptr(x),n,ptr(ix),ptr(data) if gather else None))
    meter("engine",runtime().tk_active())
    return data[:(m+63)//64] if gather else None,ix[:m+1]

def mm(x,w,gpu):
    x,w=np.ascontiguousarray(x,"f"),np.ascontiguousarray(w,"f")
    if x.shape!=(64,64) or w.shape!=x.shape:
        raise ValueError("64 by 64 leaf required")
    z=np.empty_like(x)
    check(runtime().tk_mm(ptr(x),ptr(w),ptr(z),int(gpu)))
    return z
