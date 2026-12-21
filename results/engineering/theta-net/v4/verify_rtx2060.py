#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Portable SM75 checks against the enrolled measured vertex frames."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=='__main__':bootstrap.enter()
import ctypes as C
import argparse,shutil,subprocess,hashlib,zipfile
from pathlib import Path
import numpy as np
from theta4.core import ptr,relative,Frame,NW
from seal import require_test,QUAL
from limits import CREDIT

def fixtures():
    for step in (0,160):
        path=QUAL.parent/f'sm75_{step}.npz'
        with zipfile.ZipFile(path) as h:
            if h.comment!=CREDIT.encode():raise ValueError('Reference attribution')
        with np.load(path,allow_pickle=False) as data:
            f=Frame(*(data[k] for k in ('x','m','route','code')))
            if len(f)!=1031 or data['w'].shape!=(NW,) or data['g'].shape!=(NW,):raise ValueError('Reference extent')
            yield step,f,data['w'],data['target'],data['y'],data['g']
def run():
    require_test()
    compiler=shutil.which('nvcc')
    if not compiler:
        print('SM75 unexecuted. The CUDA compiler is absent.')
        return 2
    path=Path('.work/sm75.so')
    subprocess.run([compiler,'-arch=sm_75','-std=c++17','-O3','--fmad=false','-shared','-Xcompiler','-fPIC',
        'src/theta4/cuda_sm75.cu','-o',str(path)],check=True)
    lib=C.CDLL(str(path.resolve()));lib.message75.restype=C.c_char_p
    def check(code):
        if code:raise RuntimeError(lib.message75().decode())
    rng=np.random.default_rng(411)
    q=rng.integers(-127,128,(4096,4,64),dtype='int8')
    r=rng.integers(-127,128,(4096,4,64),dtype='int8')
    z=np.empty((4096,4,4),'i')
    check(lib.int75(len(q),ptr(q),ptr(r),ptr(z)))
    if not np.array_equal(q.astype('i')@r.astype('i').transpose(0,2,1),z):raise ValueError('Integer contraction')
    for step,f,w,t,y,g in fixtures():
        ref=None
        for width in (64,1024,4096):
            a=np.empty_like(y);b=np.empty_like(g)
            check(lib.section75(len(f),width,*[ptr(v) for v in (f.x,f.m,f.route,f.code,w,t,a,b)]))
            dy=relative(a,y);dg=relative(b,g)
            print('Step',step,'tile',width,'output ppm',dy*1.e6,'gradient ppm',dg*1.e6)
            if not dy<1.e-5 or not dg<1.e-5:raise ValueError('Relative threshold')
            if ref is not None and not np.array_equal(a.view('u4'),ref.view('u4')):raise ValueError('Tile dependence')
            ref=a
    print('SM75 checks passed')
    return 0
if __name__=='__main__':raise SystemExit(run())
