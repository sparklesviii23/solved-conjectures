# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded little-endian bitstream with exact recovery of unsigned and floating words."""
import ctypes as C
from functools import lru_cache
import struct
import numpy as np
from common import native, ptr

PRIMES = (97,101,103,107,127,131,251,256)
MODULUS = 115425778890936064
HORIZON = 40
U, I, P, Z = C.c_uint32, C.c_int, C.c_void_p, C.c_size_t

@lru_cache(maxsize=1)
def lib():
    a = native("libtok.dylib")
    for name, result, args in (
        ("bound",Z,[I,I]), ("encode",Z,[P,I,I,I,I,P,Z]),
        ("decode",I,[P,Z,P,I,I,I,I]), ("starts",I,[P,I,I,I,I,P]),
        ("decimal",I,[P,I,P]), ("germs",I,[P,I,P,P]),
        ("crc",U,[P,Z]), ("contractions",None,[P]), ("causal_state",None,[P,I,P]),
        ("run",I,[P,I,I,I,P])):
        f = getattr(a, "tk_"+name)
        f.argtypes, f.restype = args,result
    return a

def words(x):
    if isinstance(x,(bytes,bytearray,memoryview)):
        x=np.frombuffer(x,dtype="u1")
    x=np.ascontiguousarray(x)
    n=len(x)
    d=x.shape[1] if x.ndim==2 else 1
    if x.ndim not in (1,2) or not 1<=d<=64 or n*d>2**31-1 or x.dtype.kind not in "iuf":
        raise ValueError("Invalid site array")
    if x.itemsize in (1,4):
        return x,n,d
    if x.itemsize==2:
        return x.astype("i4") if x.dtype.kind=="i" else x.view("u2").astype("u4"),n,d
    raise TypeError("Expected 8, 16 or 32 bits")

def encode(x, mode=0):
    v,n,d=words(x)
    a=lib()
    buf=np.empty(a.tk_bound(n,d),"u1")
    used=a.tk_encode(ptr(v),n,d,mode,v.itemsize,ptr(buf),len(buf))
    if not used:
        raise ValueError("Unsupported encoding")
    return buf[:used].tobytes()

def decode(tape, dtype="u1", *, shape=None, mode=None, max_words=100_000_000):
    if len(tape)<44:
        raise ValueError("Short tape")
    magic,n,d,kind,count,zero,bits=struct.unpack_from("<6IQ",tape)
    dt=np.dtype(dtype)
    if (magic!=0x31544b54 or n*d>max_words or not 1<=d<=64 or
        dt.kind not in "fiu" or dt.itemsize not in (1,2,4) or zero or
        kind not in (0,1,2) or (mode is not None and kind!=mode) or
        count>n or count*32<n or bits<42*count or len(tape)!=44+(bits+7)//8):
        raise ValueError("Invalid frame")
    default=(n,d) if d!=1 else (n,)
    if shape is None:
        shape=default
    if tuple(shape)!=default and tuple(shape)!=(n,d):
        raise ValueError("Shape mismatch")
    v=np.empty(shape,("i4" if dt.kind=="i" else "u4") if dt.itemsize==2 else dt)
    data=np.frombuffer(tape,"u1")
    err=lib().tk_decode(ptr(data),len(data),ptr(v),n,d,kind,v.itemsize)
    if err:
        raise ValueError(f"Malformed tape {err}")
    if dt.itemsize==2:
        u=v.astype("i2" if dt.kind=="i" else "u2")
        if not np.array_equal(u.astype(v.dtype),v):
            raise ValueError("Range")
        return u.view(dt)
    return v

def starts(x,mode=0):
    v,n,d=words(x)
    ix=np.empty(n+1,"u4")
    m=lib().tk_starts(ptr(v),n,d,mode,v.itemsize,ptr(ix))
    if m<0:
        raise ValueError("Invalid mode")
    return ix[:m+1].copy()

def germs(x):
    a,n,d=words(x)
    if a.itemsize!=1 or d!=1:
        raise ValueError("Byte stream required")
    g=np.zeros(((n//2+1+63)//64*64,64),"u1")
    ix=np.zeros(n//2+2,"u4")
    m=lib().tk_germs(ptr(a),n,ptr(g),ptr(ix))
    return g[:(m+63)//64*64].reshape(-1,64,64),ix[:m+1].copy()

def crt(x):
    v,n,d=words(x)
    if d!=1 or v.itemsize!=1:
        raise ValueError("Decimal bytes")
    g=np.empty((n,64),"u1")
    lib().tk_decimal(ptr(v),n,ptr(g))
    return g[:,16:24],g[:,24:28].copy().view("u4").ravel(),g[:,28:32].copy().view("f").ravel()

def reconstruct(residues):
    if len(residues)!=8 or any(int(r)<0 or int(r)>=p for r,p in zip(residues,PRIMES)):
        raise ValueError("CRT lane")
    return sum(int(r)*(MODULUS//p)*pow(MODULUS//p,-1,p)
               for r,p in zip(residues,PRIMES))%MODULUS

def prefix(x):
    a,n,d=words(x)
    if a.itemsize!=1 or d!=1:
        raise ValueError("Byte stream")
    out=np.empty((n,4),"u4")
    lib().tk_causal_state(ptr(a),n,ptr(out))
    return out

def scaling(x,n,repeats=3):
    a,k,d=words(x)
    if d!=1 or a.itemsize!=1 or n<=0 or n>100_000_000:
        raise ValueError("Scale")
    stats=np.empty((repeats,4),"d")
    if lib().tk_run(ptr(a),k,n,repeats,ptr(stats)):
        raise RuntimeError("Measured inverse failed")
    return stats

def ans_encode(x):
    v,n,d=words(x)
    if n>100_000_000 or d!=1 or v.itemsize!=1:
        raise ValueError("Byte frame required")
    f=lib().tk_ans_encode
    f.argtypes,f.restype=[P,I,P,Z],Z
    dest=np.empty(n*4+65536,"u1")
    k=f(ptr(v),n,ptr(dest),len(dest))
    if not k:
        raise ValueError("Entropy coding")
    return dest[:k].tobytes()

def ans_decode(tape,max_words=100_000_000):
    if len(tape)<152:
        raise ValueError("Short table")
    tag,n=struct.unpack_from("<II",tape)
    if tag!=0x31414b54 or n>max_words:
        raise ValueError("Entropy frame")
    out=np.empty(n,"u1")
    f=lib().tk_ans_decode
    f.argtypes,f.restype=[P,Z,P,I],I
    if f(ptr(np.frombuffer(tape,"u1")),len(tape),ptr(out),n):
        raise ValueError("Invalid entropy stream")
    return out

def intrinsic(coords):
    x=np.ascontiguousarray(coords,"d")
    if x.ndim!=2 or x.shape[1]!=3 or len(x)>100000000:
        raise ValueError("Coordinate shape")
    result=np.empty(len(x)//2+2,"u4")
    worst=np.empty(1,"d")
    f=lib().tk_intrinsic
    f.argtypes,f.restype=[P,I,P,P],I
    m=f(ptr(x),len(x),ptr(result),ptr(worst))
    if m<0:
        raise ValueError("Out of certified range")
    return result[:m+1],float(worst[0])
