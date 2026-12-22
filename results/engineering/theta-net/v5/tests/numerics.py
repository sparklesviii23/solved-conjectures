# (c) 2026 Vlad-Andrei Pomirleanu
"""Direct and mixed derivatives, binary-grid sums and independent CPU calculations."""
import gc
import numpy as np
import mlx.core as mx
from seal import ensure,CREDIT,digest
from schur.datasets import atom_input,labeled
from schur.runtime import fp,relative,array_id
from schur import guards
from fitting import checksum
from v3.geometry import prepare,MAIN,WIDE,DET,BF,TWO,DIRECT
from v3 import network,operator,red
from v3.stream import Stream
import train

SIZES=(127,512,1031,2048,4160)
WIDTHS=(64,256,512,4096)
def witness(n,name,source='1AON'):
    obs=atom_input("N2",source,n)
    l=prepare(obs,name)
    y=l.target(labeled(obs).ref) if n in (512,1024,2048) else np.zeros((n,4),'f')
    return l,y
def norm(a):
    return float(np.sqrt(sum(np.sum(np.asarray(q).astype('d')**2) for q in a.values())))
def error(candidate,ref):
    ensure(candidate.keys()==ref.keys() and norm(ref)>0,'Gradient keys and norm')
    return norm({k:np.asarray(candidate[k]).astype('d')-np.asarray(ref[k]) for k in ref})/norm(ref)

def unit(n,name):
    l,y=witness(n,name)
    w=network.variables(network.initialize(13,name))
    data=operator.fields(l)
    goal=mx.array(y)
    v,g=operator.mixed(w,*data,name,goal)
    mx.eval(v,g)
    a,h=operator.second(w,*data,name,goal)
    mx.eval(a,h)
    f=operator.compiled(name,n,'step')
    z,r=f(w,data,goal);mx.eval(z,r)
    q,j=f(w,data,goal);mx.eval(q,j)
    rev=error(g,h);joined=error(r,h)
    ensure(rev<.5e-6 and checksum(j)==checksum(r) and float(q)==float(z),'Pearlmutter '+name+' '+str(n)+' '+str(rev))
    return dict(author=CREDIT,model=name,sites=n,direct=float(a),loss=float(v),compiled=float(z),
                gradient_relative=rev,compiled_relative=joined,repeat_changed=0)
def large_derivatives():
    rows=[]
    for name in (MAIN,WIDE,BF,DIRECT,TWO):
        l,target=witness(4160,name)
        w=network.variables(network.initialize(13,name))
        data=operator.fields(l)
        ref=fp(operator.predict(w,*data,name))
        _,g=operator.second(w,*data,name,mx.array(target));mx.eval(g)
        del data
        stream=Stream(l,4096)
        value=stream.forward(w)
        _,grad=stream.backward(w,target);mx.eval(grad)
        out=relative(value,ref);rev=error(grad,g)
        ensure(np.isfinite([out,rev]).all(),'Cross-slab derivative')
        rows.append(dict(author=CREDIT,model=name,sites=l.n,output_relative=out,gradient_relative=rev))
        del stream,grad,g,w
        mx.clear_cache();gc.collect()
    return rows

def slicing():
    rows=[]
    for name in (MAIN,WIDE,TWO,BF,DET):
        for n in SIZES[:-1]:
            rows.append(unit(n,name))
            mx.clear_cache()
        print(name,'maximum mixed ppm',1.e6*max(a['gradient_relative'] for a in rows if a['model']==name),flush=True)
    return dict(cases=rows,supplement=large_derivatives())

def grid_check():
    rng=np.random.default_rng(42)
    a=rng.uniform(-2,2,(4160,5,6,6)).astype('f')
    a[:,:,:,0]=1.
    expected=np.rint(a.astype('d')*red.GRID).astype(np.int64).sum(0)
    peak=int(np.max(np.abs(expected)))
    ensure(2**32<peak<2**62,'Grid accumulator range')
    for width in WIDTHS:
        actual=np.zeros_like(expected)
        for j in range(0,len(a),width):
            u=mx.array(a[j:j+width])
            actual+=np.asarray(mx.sum(mx.round(u*red.GRID).astype(mx.int64),axis=0))
        ensure(np.array_equal(actual,expected),'Integer product reduction')
    return dict(author=CREDIT,terms_per_entry=len(a),unit=1./red.GRID,largest=peak,digest=array_id(expected),changed=0)

def det_case(n,step,w,source='1AON'):
    from tests.torch_cpu import run
    l,y=witness(n,DET,source)
    data=operator.fields(l);goal=mx.array(y)
    ref=fp(operator.predict(w,*data,DET))
    v,g=operator.second(w,*data,DET,goal);mx.eval(v,g)
    val,h=operator.mixed(w,*data,DET,goal);mx.eval(val,h)
    within=error(h,g)
    ensure(within<1.e-6,'One-slab mixed derivative')
    del data,h,goal
    rows=[];first=None
    for width in WIDTHS:
        stream=Stream(l,width)
        p=stream.forward(w)
        value,grad=stream.backward(w,y)
        mx.eval(grad,value)
        if first is None:first=p
        changed=int(np.count_nonzero(first.view('B')!=p.view('B')))
        grad_delta=error(grad,g)
        out=relative(p,ref)
        ensure(changed==0 and max(out,grad_delta)<1.e-6,
               f'Tiled derivative {step} {n} {width} {changed} {out} {grad_delta}')
        rows.append(dict(author=CREDIT,width=width,loss=float(value),output=array_id(p),gradient=checksum(grad),
                         changed_bytes=changed,prediction_relative=out,gradient_relative=grad_delta))
        del stream
    mx.clear_cache();gc.collect()
    pred,loss,derivative=run(l,{k:fp(x) for k,x in w.items()},y)
    host=dict(author=CREDIT,device='PyTorch CPU binary64',loss=loss,prediction_relative=relative(p,pred),
              potential_relative=relative(p[:,0],pred[:,0]),force_relative=relative(p[:,1:],pred[:,1:]),
              gradient_relative=error(grad,derivative),direct_relative=error(g,derivative))
    peak=max(v for k,v in host.items() if k.endswith('_relative'))
    ensure(peak<5.e-6,f'Independent reference {n} {step} {peak}')
    print('Det16',step,source,n,'CPU ppm',round(peak*1e6,5),'stream ppm',
          round(max(r['gradient_relative'] for r in rows)*1e6,5),flush=True)
    return dict(author=CREDIT,source=source,step=step,sites=n,objective='archived' if n in (512,2048) else 'output norm',
                widths=rows,device=host,unsliced=float(v),one_slab_relative=within)

def deterministic():
    rows=[]
    def visit(step,w,grad):
        if step in (0,100):
            for source,sizes in (('1AON',SIZES),('3WU2',(512,2048))):
                for n in sizes:
                    rows.append(det_case(n,step,w,source))
                    mx.clear_cache();gc.collect();guards.charge()
    trial=train.run(DET,13,train.dataset(DET),100,visit)
    return dict(cases=rows,trial=trial,integer=grid_check())
