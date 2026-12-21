# (c) 2026 Vlad-Andrei Pomirleanu
"""Create finite paired device fixtures, without any validation labels."""
import numpy as np
from omega.runtime import setup
from theta3.folded import Section
from theta3.training import Solver,flat
from storage import save_weights,load_weights,array_digest
from inputs import AUTHOR
from verify_rtx2060 import FIX,suite

def check():
    o=setup("metal")
    for mode in ("initial","fitted"):
        tr=Solver(o,-1.,2)
        if mode=="fitted":
            w=load_weights(FIX/"fitted.npz")
            tr.w=flat(o,o.convert({k:w[k] for k in tr.sizes}))
        for n in (256,1024):
            path=FIX/f"sm75_{n}_{mode}.npz"
            with Section(n,reference=True) as sec:
                sec.prepare()
                weight=o.numpy(sec.weights(o,tr.unravel(tr.w))).copy()
                gradient=o.numpy(sec.gradients(tr)).copy()
                _,g,q,ch=sec.slab(0)
                if n==1024:
                    ids=np.empty(8,"i");radial=np.empty(64,"f")
                    if sec.lib.section_basis(sec.ptr,ids.ctypes.data,radial.ctypes.data):sec.fail()
                    if not np.array_equal(ch[4:12],(2*ids+1)*n//256):raise ValueError("Pivot basis")
                    basis=FIX/"sm75_frame.npz"
                    if basis.exists():
                        old=load_weights(basis)
                        if not np.array_equal(old["pivot"],ids) or old["radial"].tobytes()!=radial.tobytes():
                            raise ValueError("Frame changed")
                    else:save_weights(basis,dict(pivot=ids,radial=radial))
                x=np.empty((n,3),"f")
                ctx=np.empty((n//64,64),"f")
                if sec.lib.section_observations(sec.ptr,x.ctypes.data,ctx.ctypes.data):sec.fail()
                arrays=dict(descriptor=sec.f,gate=sec.v,gradient=gradient,weight=weight,cotangent=sec.bar,
                    coordinates=sec.out,germs=g,codes=q,chart=ch,context=ctx)
                if path.exists():
                    trial=load_weights(path)
                    for key,v in arrays.items():
                        if array_digest(v)!=array_digest(trial[key]):raise ArithmeticError("Portable fixture changed")
                else:save_weights(path,arrays)
    return suite(setup("cpu"))
