# (c) 2026 Vlad-Andrei Pomirleanu
"""Build the local numerical library and check the process budget."""
import ctypes as C
import sys,os,time,subprocess,hashlib
from pathlib import Path
import numpy as np
from limits import ROOT,space
from seal import ensure
from . import guards

def fp(x):
    if type(x).__module__.startswith('mlx'):
        import mlx.core as mx
        if x.dtype==mx.bfloat16:x=x.astype(mx.float32)
    return np.ascontiguousarray(x,dtype=np.float32)
def ix(x):return np.ascontiguousarray(x,dtype=np.int32)
def ptr(x):
    if x is None:return C.c_void_p(0)
    if not x.flags.c_contiguous:raise ValueError("Non-contiguous field")
    return C.c_void_p(x.ctypes.data)
def array_id(x):return hashlib.sha256(memoryview(np.ascontiguousarray(x)).cast('B')).hexdigest()
def relative(a,b):
    a,b=np.asarray(a,dtype='d'),np.asarray(b,dtype='d')
    return float(np.linalg.norm(a-b)/max(1.e-30,np.linalg.norm(b)))

def lib():
    if hasattr(lib,'instance'):return lib.instance
    sources=sorted(Path('native').glob('*.mm'))+sorted(Path('native').glob('*.cpp'))
    watch=sources+sorted(Path('native').glob('*.h'))+[Path(__file__)]
    key=hashlib.sha256(b''.join(p.read_bytes() for p in watch)).hexdigest()[:20]
    path=ROOT/'.work'/('numerics-'+key+'.dylib')
    if not path.exists():
        space(44000000)
        opts='clang++ -O3 -std=c++20 -mcpu=apple-m4 -fno-math-errno -ffp-contract=off -fobjc-arc -framework Metal -framework Foundation -framework Accelerate -dynamiclib'.split()
        part=path.with_suffix('.part')
        subprocess.run(opts+list(map(str,sources))+['-o',str(part)],check=True)
        part.replace(path)
    dll=C.CDLL(str(path))
    if hasattr(dll,'reserved_bytes'):
        dll.reserved_bytes.restype=C.c_uint64
        dll.message.restype=C.c_char_p
        guards.native_counter(dll.reserved_bytes)
    lib.instance=dll
    return dll

def check(status):
    if status:raise ArithmeticError(lib().message().decode())
def sync():
    import mlx.core as mx
    mx.synchronize()
def output(x):
    import mlx.core as mx
    return np.array(x.astype(mx.float32),copy=True)
