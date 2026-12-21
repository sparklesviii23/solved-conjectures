# (c) 2026 Vlad-Andrei Pomirleanu
"""A single per-site parameterization for all finite orders."""
from dataclasses import dataclass
import ctypes as C
from pathlib import Path
import numpy as np
import hashlib,subprocess,sys,os,time
from theta4 import guards
from limits import ROOT,space

NW=749760
LINEAR=180*64*64
DICT=LINEAR+192
DEPTH=10
TILE=4096
ARENA=2*16*1024**2
def digest(a):
    return hashlib.sha256(memoryview(np.ascontiguousarray(a)).cast('B')).hexdigest()
def ptr(a):
    if a is None:return None
    if not a.flags.c_contiguous:raise ValueError("Noncontiguous native argument")
    return C.c_void_p(a.ctypes.data)
def require(a,shape,dtype):
    if not isinstance(a,np.ndarray) or a.shape!=shape or a.dtype!=dtype or not a.flags.c_contiguous:
        raise ValueError(f'Expected {shape}, {dtype}')
def init(seed):
    w=np.random.default_rng(seed).standard_normal(NW,dtype=np.float32)
    w[:LINEAR]*=.09375
    w[LINEAR:DICT]*=.025
    w[DICT:]*=.01
    return w
def blocks(g):
    return np.r_[np.linalg.norm(g[:LINEAR].reshape(180,-1),axis=1),np.linalg.norm(g[LINEAR:DICT]),np.linalg.norm(g[DICT:])]
@dataclass(frozen=True)
class Frame:
    x:np.ndarray
    m:np.ndarray
    route:np.ndarray
    code:np.ndarray
    def __len__(self):return self.x.shape[0]
    def __post_init__(self):
        n=len(self)
        if not 0<n<=1048576:raise ValueError("Order")
        require(self.x,(n,64),np.float32)
        require(self.m,(n,64),np.float32)
        require(self.route,((n+7)//8,10),np.uint16)
        require(self.code,(n,),np.uint16)
        if self.route[:,:6].max()>=16 or self.route[:,6:].max()>=20 or self.code.max()>=4096:raise ValueError("Routing")
    def tile(self,first,size):
        if first%8:raise ValueError("Eight-site alignment")
        r=slice(first,first+size)
        return Frame(self.x[r],self.m[r],self.route[first//8:(first+size+7)//8],self.code[r])
    def groups(self,k):
        r=(8*k[:,None]+np.arange(8)).reshape(-1)
        return Frame(self.x[r],self.m[r],self.route[k],self.code[r]),r
    def stamp(self):
        return [digest(t) for t in (self.x,self.m,self.route,self.code)]
def library():
    if hasattr(library,'lib'):return library.lib
    sources=sorted(Path('native').glob('*.mm'))+sorted(Path('native').glob('*.cpp'))
    watch=sources+sorted(Path('native').glob('*.h'))+[Path(__file__)]
    key=hashlib.sha256(b''.join(p.read_bytes() for p in watch)).hexdigest()[:16]
    out=ROOT/'.work'/('atlas-'+key+'.dylib')
    if not out.exists():
        space(36000000)
        args='clang++ -O3 -std=c++20 -mcpu=apple-m4 -ffp-contract=off -fobjc-arc -framework Metal -framework Foundation -framework Accelerate -lz -dynamiclib'.split()
        subprocess.run(args+list(map(str,sources))+['-o',str(out)],check=True)
    lib=C.CDLL(str(out))
    lib.active4.restype=C.c_uint64
    lib.message4.restype=C.c_char_p
    lib.atlas4.argtypes=[C.c_int,C.c_int]+[C.c_void_p]*11
    guards.native_counter(lib.active4)
    library.lib=lib
    return lib
@dataclass
class Result:
    y:np.ndarray
    g:np.ndarray|None
    wall:float
    gpu:float=0.
    active:int=0
    hidden:np.ndarray|None=None
    words:np.ndarray|None=None
    preceding:np.ndarray|None=None
def metal(frame,w,target=None,width=TILE,capture=False):
    n=len(frame)
    if not 8<=width<=TILE or width%8:raise ValueError("Tile extent")
    lib=library()
    require(w,(NW,),np.float32)
    if target is not None:require(target,(n,3),np.float32)
    guards.reserve(ARENA+NW*16+n*(12+1024*capture))
    y=np.empty((n,3),'f')
    g=None if target is None else np.empty_like(w)
    hidden=np.empty((2,n,64),'f') if capture else None
    words=np.empty((2,n,64),'i') if capture else None
    sec=np.zeros(1,'d')
    args=tuple(ptr(a) for a in (frame.x,frame.m,frame.route,frame.code,w,target,y,g,hidden,words,sec))
    t=time.perf_counter()
    status=lib.atlas4(n,width,*args)
    dt=time.perf_counter()-t
    if status:raise RuntimeError(lib.message4().decode())
    if not np.isfinite(y).all() or g is not None and not np.isfinite(g).all():raise ArithmeticError("Nonfinite section")
    guards.charge()
    return Result(y,g,dt,float(sec[0]),lib.active4(),hidden[0] if capture else None,words,hidden[1] if capture else None)

def initial_words(frame,w,width=4096):
    n=len(frame)
    if n>131072 or width not in (64,1024,4096):raise ValueError("Inverse witness extent")
    require(w,(NW,),np.float32)
    words=np.empty((2,n,64),'i')
    sec=np.zeros(1,'d')
    lib=library()
    args=tuple(ptr(a) for a in (frame.x,frame.m,frame.route,frame.code,w,None,None,None,None,words,sec))
    if lib.atlas4(n,-width,*args):raise RuntimeError(lib.message4().decode())
    return words
def cpu(frame,w,target=None,kind='torch'):
    """Independent FP32 matrix arithmetic and differentiation of the grid lift."""
    n=len(frame)
    guards.reserve(140000000+n*96000)
    t=time.perf_counter()
    if kind=='torch':
        import torch as xp
        xp.set_num_threads(2)
        make=xp.as_tensor
        stop=lambda z:z.detach()
        array=lambda z:z.detach().numpy().copy()
    elif kind=='mlx':
        import mlx.core as xp
        xp.set_default_device(xp.cpu)
        make=xp.array
        stop=xp.stop_gradient
        array=lambda z:np.asarray(z).copy()
    else:raise ValueError("Arithmetic")
    def pad(x):
        return make(np.pad(x,((0,-n%8),(0,0))))
    X=pad(frame.x)
    M=pad(frame.m)
    code=make(frame.code.astype('i'))
    route=make(frame.route.astype('i'))
    T=make(target) if target is not None else None
    def grid(x):
        q=xp.round(x*16777216.)/16777216.
        return x+stop(q-x)
    def f(u):
        W=u[:LINEAR].reshape(180,64,64)
        def proj(h,k):
            idx=4+16*k if k<6 else 100+20*(k-6)
            return (h.reshape(-1,8,64)@W[idx+route[:,k]]).reshape(-1,64)
        z=[grid(xp.tanh(X@W[2*j]+M@W[2*j+1])) for j in range(2)]
        for k in range(6):
            z[1-k%2]=z[1-k%2]+grid((-.25 if k%2 else .25)*xp.tanh(proj(z[k%2],k)+.125*M))
        h=(z[0]+z[1])*.5
        for k in range(6,10):
            h=h+.375*xp.tanh(proj(h,k)+.125*X)
        y=h[:n]@u[LINEAR:DICT].reshape(64,3)+.125*u[DICT:].reshape(4096,3)[code]
        if T is None:return y
        return ((y-T)**2).mean()*.5,y
    u=make(w)
    if target is None:
        y=f(u);g=None
    elif kind=='torch':
        u.requires_grad_(True)
        loss,y=f(u)
        loss.backward()
        g=array(u.grad)
    else:
        (_,y),v=xp.value_and_grad(f)(u)
        xp.eval(y,v)
        g=array(v)
    y=array(y)
    return Result(y,g,time.perf_counter()-t)
def relative(a,b):
    return float(np.linalg.norm((a-b).astype('d'))/max(1.e-30,np.linalg.norm(b.astype('d'))))
