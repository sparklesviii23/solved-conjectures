#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Local Turing suite. The fixed references have no held-out observations."""
import sys
sys.dont_write_bytecode=True
import bootstrap
if __name__=="__main__":bootstrap.enter()
from pathlib import Path
import ctypes as ct
import time,os,json,hashlib
import numpy as np
from omega import guards
from omega.runtime import setup
from theta3.folded import TERM,transport,relative,supervision,SEED
from theta3.training import Solver,flat
from theta3.lattice import conditioning
from storage import load_weights,array_digest
from inputs import AUTHOR,serialize
from custody import digest
ROOT=Path(__file__).resolve().parent
OUT=ROOT/".work/sm75"
FIX=ROOT/"results/phase"
ORDERS=tuple(2**j for j in range(8,23))+(10485760,)

def load_lib():
    lib=ct.CDLL(str(OUT/"section.so"))
    p,i,s=ct.c_void_p,ct.c_int,ct.c_size_t
    for name,args,r in [("open",[i,i,i],p),("close",[p],None),("bytes",[p],s),
                   ("prepare",[p,ct.c_uint64]+[p]*7,i),("sweep",[p]*5,i),
                   ("error",[],ct.c_char_p),("owner",[],ct.c_char_p),("device",[],ct.c_char_p),("used",[],s),("inputs",[p,p,p],i),("dot",[p,p],i)]:
        f=getattr(lib,"sm75_"+name)
        f.argtypes=args;f.restype=r
    if lib.sm75_owner()!=AUTHOR.encode():raise ValueError("Binary owner")
    return lib
def ptr(x):
    return int(x.ctypes.data) if x is not None else None
class Section:
    def __init__(self,lib,n,train):
        self.lib=lib;self.n=n;self.train=train
        self.f=np.empty((64,48),'f')
        self.x=np.empty((n,3),'f')
        self.bar=np.empty(TERM,'f')
        self.errors=np.empty(n if train else 1,'f')
        self.goal=supervision(n) if train else None
        self.handle=lib.sm75_open(n,16 if n>1048576 else 64,int(train))
        if not self.handle:self.fail()
    def __enter__(self):return self
    def __exit__(self,*args):self.lib.sm75_close(self.handle)
    def fail(self):raise RuntimeError(self.lib.sm75_error().decode())
    def prepare(self,ref=None):
        frame=load_weights(FIX/"sm75_frame.npz")
        piv=np.ascontiguousarray((2*frame["pivot"]+1)*self.n//256,"i")
        radial=np.ascontiguousarray(frame["radial"],"f")
        v=g=q=None
        if ref is not None:
            v,g,q=ref["context"],ref["germs"],ref["codes"]
            piv=ref["chart"][4:12].copy()
        if self.lib.sm75_prepare(self.handle,SEED,*(ptr(a) for a in (piv,radial,self.goal,self.f,v,g,q))):
            self.fail()
        self.v=conditioning(self.f,None)
    def run(self,w):
        w=np.require(w,np.float32,["C"])
        if w.shape!=(TERM,) or not np.isfinite(w).all():raise ValueError("Weights")
        if self.lib.sm75_sweep(self.handle,ptr(w),ptr(self.x),ptr(self.bar),ptr(self.errors)):self.fail()
        if not np.isfinite(self.x).all(): raise ArithmeticError("Nonfinite coordinates")
        if self.train and not (np.isfinite(self.bar).all() and np.isfinite(self.errors).all()):
            raise ArithmeticError("Nonfinite gradient")
        guards.charge()
        return self.x

def reference(o,tr,fitted):
    if fitted:
        w=load_weights(FIX/"fitted.npz")
        return flat(o,o.convert({k:w[k] for k in tr.sizes}))
    return tr.w

def suite(o,lib=None):
    results=[]
    for mode in ("initial","fitted"):
        for n in (256,1024):
            path=FIX/f"sm75_{n}_{mode}.npz"
            data=load_weights(path)
            tr=Solver(o,-1.,2)
            vec=reference(o,tr,mode=="fitted").detach().requires_grad_(True)
            f=o.array(data["descriptor"]);v=o.array(data["gate"])
            w=transport(o,tr.unravel(vec),f,v)
            probe=relative(o.numpy(w),data["weight"])
            if not probe<1.e-5:raise ArithmeticError("Weight transport")
            if lib:
                with Section(lib,n,True) as s:
                    s.prepare()
                    germs=np.empty_like(data["germs"])
                    codes=np.empty_like(data["codes"])
                    if lib.sm75_inputs(s.handle,ptr(germs),ptr(codes)):s.fail()
                    if germs.tobytes()!=data["germs"].tobytes() or codes.tobytes()!=data["codes"].tobytes():
                        raise ArithmeticError("Counter-based input changed")
                    if relative(s.f,data["descriptor"])>=1.e-5:raise ArithmeticError("Descriptor movement")
                    s.prepare(data)
                    dots=np.empty((n,4,4),'i')
                    if lib.sm75_dot(s.handle,ptr(dots)):s.fail()
                    q=data["codes"].astype("i")
                    if not np.array_equal(dots,q@np.roll(q,-17,0).swapaxes(1,2)):raise ArithmeticError("Integer dot")
                    a=s.run(o.numpy(w)).copy();bar=s.bar.copy()
                    if s.run(o.numpy(w)).tobytes()!=a.tobytes() or s.bar.tobytes()!=bar.tobytes():
                        raise ArithmeticError("Repeat mismatch")
                    output_error=relative(a,data["coordinates"])
                    coefficient_error=relative(bar,data["cotangent"])
            else:
                bar=data["cotangent"];output_error=coefficient_error=None
            g=o.xp.autograd.grad(w,vec,o.array(bar))[0]
            gradient_error=relative(o.numpy(g),data["gradient"])
            if max(v for v in (gradient_error,output_error,coefficient_error) if v is not None)>=1.e-5:
                raise ArithmeticError((mode,n,gradient_error,output_error,coefficient_error))
            results.append(dict(author=AUTHOR,n=n,mode=mode,sha256=digest(path),
               weight=probe,gradient=gradient_error,forward=output_error,compact=coefficient_error))
    return dict(author=AUTHOR,rows=results,device="SM75" if lib else "CPU transport only")

def run(o,lib,n):
    fit=n<=1048576
    tr=Solver(o,-1.,0)
    with Section(lib,n,False) as s:
        t=time.perf_counter_ns()
        s.prepare()
        t1=time.perf_counter_ns()
        w=transport(o,tr.unravel(tr.w),o.array(s.f),o.array(s.v))
        x=s.run(o.numpy(w))
        t2=time.perf_counter_ns()
        code=array_digest(x)
        if array_digest(s.run(o.numpy(w)))!=code:raise ArithmeticError("Forward repeat")
        row=dict(author=AUTHOR,n=n,prep_ns=t1-t,forward_ns=t2-t1,bytes=int(lib.sm75_bytes(s.handle)),
                 used_bytes=int(lib.sm75_used()),sha256=code,repeat=True,finite=True)
        del x
    if fit:
        with Section(lib,n,True) as s:
            s.prepare()
            begin=time.perf_counter_ns()
            vec=tr.w.detach().requires_grad_(True)
            w=transport(o,tr.unravel(vec),o.array(s.f),o.array(s.v))
            s.run(o.numpy(w))
            g=o.xp.autograd.grad(w,vec,o.array(s.bar))[0]
            loss=o.array(float(s.errors.astype(float).sum()))
            tr.optimize(g,loss,.0001,None,"A")
            o.finite(tr.readout(),tr.w,tr.m,tr.v)
            row.update(step_ns=time.perf_counter_ns()-begin,objective=loss.item(),step_device=int(lib.sm75_used()),
                       updates=tr.step,gradient_norm=float(g.norm().item()))
            if row["step_device"]>=6800000000:raise MemoryError("Training budget")
    row["memory"]=guards.receipt()
    if row["memory"]["combined_peak"]>=9500000000:raise MemoryError("Combined budget")
    print(n,row["forward_ns"],row.get("step_ns"),row["used_bytes"],flush=True)
    return row

def main():
    portable=sys.argv[1:]==["--portable"]
    if sys.argv[1:] and not portable:raise ValueError("Use --portable for a host-only readout")
    guards.install()
    o=setup("cpu")
    if portable:
        print(serialize(suite(o)));return
    lib=load_lib()
    guards.native_counter(lib.sm75_used)
    p=suite(o,lib)
    rows=[run(o,lib,n) for n in ORDERS]
    result=dict(author=AUTHOR,source=digest(ROOT/"src/theta3/cuda_sm75.cu"),checks=p,
                hardware=lib.sm75_device().decode(),runs=rows,memory=guards.receipt())
    (OUT/"rtx2060.json").write_text(serialize(result))
    print("SM75 parity and sweep complete")

if __name__=="__main__":main()
