# (c) 2026 Vlad-Andrei Pomirleanu
"""A materialized slab oracle, independent tape pullback and full-vector gradient checks."""
import numpy as np
from theta3.folded import Section,relative
from theta3.training import Solver
from theta3.hankel import integers
from inputs import AUTHOR
from omega import guards

def fields(sec):
    # Germ vectors and codes are the only global inputs. Neither half-edge nor slot tables are retained.
    n=sec.n
    codes=np.empty((n,4,sec.rank),'b')
    germ=np.empty((n,64),'u1')
    for t in range(sec.tiles):
        a,b,q,ch=sec.slab(t)
        start=t*sec.tile
        germ[start:start+len(b)]=b
        codes[start:start+len(q)]=q
    nbr=germ[:,32:48].copy().view('i')
    rev=germ[:,48:52]
    rows=np.arange(n)
    bit_errors=failed=0
    for s in range(4):
        live=nbr[:,s]>=0
        if not np.all(rev[live,s]<4):raise ArithmeticError("Reverse range")
        actual=nbr[nbr[live,s],rev[live,s]]
        if not np.array_equal(actual,rows[live]):raise ArithmeticError("Broken reciprocal")
        if s and np.any(nbr[live,s]<=nbr[live,s-1]):raise ArithmeticError("Unsorted halo")
    for t in range(sec.tiles):
        a,b,q,ch=sec.slab(t)
        failed+=int(np.sum(~np.isfinite(a[:,:,:30])))
        row=rows[t*sec.tile:t*sec.tile+len(a)]
        if len(row)>4096:raise MemoryError("Witness overflow")
        for slot in range(16):
            if slot<8:j=np.full_like(row,ch[4+slot])
            elif slot<12:
                j=(row//64)*64+ch[12+slot-8]
                j[j>=n]=-1
            else:j=nbr[row,slot-12]
            ok=j>=0
            ref=integers(codes,row[ok],j[ok]).reshape(-1,16).astype('f')
            measured=a[ok,slot,30:]
            bit_errors+=int(np.count_nonzero(ref.view('I')!=measured.copy().view('I')))
    if failed or bit_errors: raise ArithmeticError(f"Edge fields {failed}, lattice entries {bit_errors}")
    return dict(author=AUTHOR,rows=n,radial_slots=16*n,coordinates=30*16*n,
                mode_coordinates=256*n,lattice_changes=bit_errors,changed_fields=failed,
                materialized_max_rows=min(n,sec.tile),halo_reciprocal=True)

def certificate(o,n):
    if n not in (4160,8255):raise ValueError("Reference orders")
    solver=Solver(o,-1.,2)
    with Section(n,reference=True) as sec:
        sec.prepare()
        result=fields(sec)
        g0=o.numpy(sec.gradients(solver)).copy()
        x0=sec.out.copy()
        p0=sec.bar.copy()
        val=sec.value[0]
    if not (np.isfinite(g0).all() and np.linalg.norm(g0)>0):raise ArithmeticError("Reference derivative")
    checks=[]
    for width in (64,1024,4096):
        with Section(n,width) as sec:
            sec.prepare()
            g=o.numpy(sec.gradients(solver))
            err=relative(g,g0)
            changed=int(np.count_nonzero(sec.out.view('I')!=x0.view('I')))
            a=relative(sec.bar,p0)
            checks.append(dict(author=AUTHOR,width=width,n=n,forward_bits=changed,
                gradient=err,contracted_derivative=a,loss=float(sec.value[0]),reference_loss=float(val),
                allocation=sec.report))
            print("Section",n,width,changed,err,a,flush=True)
    if any(v["forward_bits"] or v["gradient"]>=5.e-7 for v in checks):
        raise ArithmeticError(str([(v["width"],v["forward_bits"],v["gradient"]) for v in checks]))
    return dict(author=AUTHOR,fields=result,widths=checks,derivative_norm=float(np.linalg.norm(g0)))

def small(o):
    solver=Solver(o,-1.,0)
    out={}
    for rank in (64,16):
        with Section(512,train=False,rank=rank) as x:
            x.prepare()
            w=o.numpy(x.weights(o,solver.unravel(solver.w)))
            y=x.execute(w).copy()
            if x.execute(w).tobytes()!=y.tobytes():raise ArithmeticError("Repeat mismatch")
            out[str(rank)]=dict(author=AUTHOR,norm=float(np.linalg.norm(y)),stats=x.report)
            if rank==64:
                try:
                    x.pointwise()
                    z=x.execute(w,ane=True).copy()
                    change=relative(z,y)
                    repeat=z.tobytes()==x.execute(w,ane=True).tobytes()
                    out["lift"]=dict(author=AUTHOR,change=change,repeat=repeat,stats=x.report)
                except RuntimeError as err:
                    print("Pointwise diagnostic",str(err)[:480],flush=True)
                    out["lift"]=dict(author=AUTHOR,status="unavailable")
    with Section(256,train=True) as x:
        x.prepare()
        before=o.numpy(solver.w).copy()
        v=float(x.update(solver).item())
        chk=solver.readout()
        o.finite(chk)
        if np.array_equal(before,o.numpy(solver.w)):raise ArithmeticError("No Adam change")
        out["step"]=dict(author=AUTHOR,loss=v,report=x.report)
    return out
