# (c) 2026 Vlad-Andrei Pomirleanu
"""Numerical witnesses for row slicing, fixed-grid reductions and CPU devices."""
import numpy as np
import mlx.core as mx
from schur.datasets import atom_input,labeled
from schur.models import loss,variables
from schur.runtime import relative,fp,array_id
from v2.geometry import DET,BF,WIDE,MAIN,prepare
from v2.operator import fields,network,full
from v2.stream import streamed
from v2.weights import initialize
from seal import ensure,CREDIT
def grad_error(x,y):
    ensure(set(x)==set(y),'Gradient keys')
    def flatten(table):return np.concatenate([fp(table[k]).ravel() for k in sorted(table)])
    return relative(flatten(x),flatten(y))
def cpu(layout,w,y):
    with mx.stream(mx.cpu):
        args=fields(layout)
        model=variables({k:fp(v).copy() for k,v in w.items()})
        gold=mx.array(layout.target(y)[:len(layout)])
        def objective(a):
            p=network(a,args,DET,cpu=True)
            return loss('N2',p[:len(layout)],gold),p
        (_,p),g=mx.value_and_grad(objective)(model)
        mx.eval(p,g)
        return layout.restore(fp(p)),{k:fp(v).copy() for k,v in g.items()}
def witness(n,source='1AON'):
    o=atom_input('N2',source,n)
    # Off-schedule sizes exercise a zero-target output-norm objective. No new reference summation.
    y=labeled(o).ref if n in (512,1024,2048) else np.zeros((n,4),'f')
    return o,y
def det_case(n,step,w):
    from tests.torch_cpu import evaluate
    from fitting import checksum
    o,y=witness(n)
    layout=prepare(o,DET)
    p=full(layout,w)
    _,g=full(layout,w,y)
    record=[];signature=None
    for width in (64,256,512,4096):
        result=streamed(layout,w,width=width)
        value,grad=streamed(layout,w,y,width)
        key=(array_id(result),checksum(grad))
        if signature is None:signature=key
        changed=np.count_nonzero(result.view('B')!=p.view('B'))
        error=grad_error(grad,g)
        ensure(changed==0 and key==signature,'Deterministic widths')
        ensure(error<.5e-6,f'Deterministic reverse {n} {width} {error}')
        record.append(dict(author=CREDIT,width=width,loss=value,output=key[0],gradient=key[1],
                           changed_bytes=int(changed),gradient_relative=error))
    host=[]
    for name,test in (('MLX CPU',cpu),('PyTorch CPU',evaluate)):
        pred,derivative=test(layout,w,y)
        out=relative(pred,p);rev=grad_error(derivative,grad)
        ensure(max(out,rev)<5.e-6,f'CPU agreement {name} {n} {out} {rev}')
        host.append(dict(author=CREDIT,device=name,prediction_relative=out,gradient_relative=rev,
                         potential_relative=relative(pred[:,0],p[:,0]),force_relative=relative(pred[:,1:],p[:,1:])))
    print('Det16',step,n,'CPU maximum ppm',round(max(max(t['prediction_relative'],t['gradient_relative']) for t in host)*1e6,5),
          'slicing ppm',round(error*1e6,5),flush=True)
    return dict(author=CREDIT,step=step,sites=n,widths=record,devices=host)
def grid_check():
    from v2.operator import grid_terms,GRID
    rng=np.random.default_rng(42)
    graph=prepare(witness(4160)[0],DET)
    u=graph.ug
    s=rng.uniform(-2,2,(len(u),5,64,8)).astype('f')
    s[:,:,:,0]=1.
    expected=np.zeros((5,12,8),dtype='int64')
    for leaf,source in zip(u,s):
        expected+=np.rint((leaf[...,None]*source[...,None,:])*GRID).astype('int64').sum(1)
    peak=int(np.max(np.abs(expected)))
    ensure(2**32<peak<2**62,'Grid accumulator range')
    for width in (64,256,512,4096):
        actual=np.zeros_like(expected)
        for j in range(0,len(u),width//64):
            sl=slice(j,j+width//64)
            actual+=np.asarray(grid_terms(mx.array(u[sl]),mx.array(s[sl])))
        ensure(np.array_equal(actual,expected),'Integer product reduction')
    return dict(author=CREDIT,terms_per_entry=4160,unit=1./GRID,largest=peak,digest=array_id(expected),changed=0)
def deterministic():
    from train import run,dataset
    rows=[]
    def visit(step,w,grad):
        if step in (0,100):
            for n in (127,512,1031,2048,4160):
                rows.append(det_case(n,step,w))
    trial=run(DET,13,dataset(DET),100,visit)
    return dict(cases=rows,trial=trial,integer=grid_check())
def slicing():
    rows=[];w=variables(initialize(13))
    for n in (127,512,1031,2048):
        o,y=witness(n)
        for name in ((MAIN,WIDE,BF) if n==2048 else (MAIN,)):
            graph=prepare(o,name)
            p=full(graph,w)
            a,g=full(graph,w,y)
            _,repeat=full(graph,w,y)
            ensure(grad_error(g,repeat)==0.,'Repeated gradients')
            for width in ((64,256,512,4096) if name==MAIN else (512,)):
                x=streamed(graph,w,width=width)
                b,d=streamed(graph,w,y,width)
                out=relative(x,p);rev=grad_error(d,g)
                ensure(max(out,rev)<(.5e-6 if name==MAIN else 1.e-6),f'Sliced {n} {name} {width} {out} {rev}')
                rows.append(dict(author=CREDIT,model=name,n=n,width=width,forward_relative=out,
                                 gradient_relative=rev,loss=[a,b],gradient_repeated=True))
    return dict(sliced=rows)
