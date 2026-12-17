"""© 2026 Vlad-Andrei Pomirleanu. Single-device benchmark with synchronized measurements."""
import gc,time,json,statistics,traceback
from pathlib import Path
import torch
from src.cuda_block import Packed,weights,dense
from planar_trimul import triton_kernels as tk

device='cuda'
spec=json.load(open('spec.json'))
torch.manual_seed(101)
torch.backends.cuda.matmul.allow_tf32=False
started=time.monotonic()
results=dict(device=torch.cuda.get_device_name(),torch=torch.__version__,cuda=torch.version.cuda,
             early=spec['early'],roof={},rows=[])


def save():
    tmp=Path('out/bench.tmp')
    tmp.write_text(json.dumps(results,indent=2,allow_nan=False))
    tmp.replace('out/bench.json')


def clean():
    gc.collect()
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats()


def timed(fn,count=10,warm=2,validate=False):
    for _ in range(warm):
        y=fn()
        del y
    torch.cuda.synchronize()
    torch.cuda.reset_peak_memory_stats()
    events,wall=[],[]
    a,b=torch.cuda.Event(enable_timing=True),torch.cuda.Event(enable_timing=True)
    for _ in range(count):
        start=time.perf_counter()
        a.record()
        y=fn()
        b.record()
        b.synchronize()
        wall.append((time.perf_counter()-start)*1e3)
        events.append(a.elapsed_time(b))
        peak=torch.cuda.max_memory_allocated()/1e9
        if validate and len(events)==count:
            for x in (y if isinstance(y,tuple) else (y,)):
                for t in x.split(16):
                    if not torch.isfinite(t).all():
                        raise ValueError('Nonfinite output')
        del y
    return dict(ms=statistics.median(events),wall_ms=statistics.median(wall),samples=events,wall_samples=wall,
                gb=peak)


def roof():
    for dt in (torch.float16,torch.bfloat16,torch.float32):
        for n in (1024,4096):
            a=torch.randn(n,n,device=device,dtype=dt)
            b=torch.randn_like(a)
            t=timed(lambda:a@b,20 if n==1024 else 6,1)
            results['roof'][str(dt)+'_'+str(n)]=2*n**3/t['ms']/1e9
    x=torch.randn(2**26,device=device)
    h=x.half()
    results['roof']['fp32_copy_GBs']=2*x.nbytes/timed(lambda:x*1.0001,10,1)['ms']/1e6
    results['roof']['fp16_add_GBs']=3*h.nbytes/timed(lambda:h+h,10,1)['ms']/1e6


def triton():
    assert tk.HAVE_TRITON
    x=torch.randn(8,256,256,device=device,dtype=torch.float16)/8
    triples=torch.tensor([[i,i,i] for i in range(4)],device=device)
    u=torch.randn(8,4,64,12,device=device,dtype=x.dtype)/8
    c=torch.randn(8,4,12,4,12,device=device,dtype=x.dtype)/8
    for name,args in [('near_field',(x,x,triples,64)),('far_expand',(u,c,u))]:
        try:
            fn=getattr(tk,name)
            ref=getattr(tk,name+'_reference')(*args)
            err=float((fn(*args)-ref).float().norm()/ref.float().norm())
            results[name]=dict(relative_error=err,**timed(lambda:fn(*args)))
        except Exception as e:
            results[name]=dict(error=str(e)[:400])
            try:
                args=tuple(t.float() if isinstance(t,torch.Tensor) and t.is_floating_point() else t for t in args)
                ref=getattr(tk,name+'_reference')(*args)
                err=float((fn(*args)-ref).norm()/ref.norm())
                results[name+'_fp32']=dict(relative_error=err,**timed(lambda:fn(*args)))
            except Exception as e2:
                results[name+'_fp32']=dict(error=str(e2)[:400])


def bench(n,method,dt,depth):
    c=128
    rank=16 if method=='h2_r16' else 12
    adaptive=method=='h2_adaptive'
    blocks=1 if depth==1 else 2*depth
    early=0 if not adaptive else (0 if depth==1 else 2*spec['early'])
    w=[weights(c,device,dt) for _ in range(blocks)]
    dense_first=method=='dense' or early>0
    p=None if method=='dense' else Packed(n,rank,device,dt,chunk=16 if n<16384 else 8)
    def rand(*shape):
        return torch.randn(*shape,c,device=device,dtype=dt)
    if dense_first:
        z=rand(n,n)
    else:
        z=(rand(p.np,64,64),rand(p.m*p.m,rank,rank))
    def forward():
        state=z
        for i in range(blocks):
            if p is None or i<early:
                state=dense(state,w[i],i%2)
            else:
                if i==early and early:
                    state=p.compress(state)
                state=p.block(state,w[i],i%2)
        return state
    df=12*n*n*c*c+2*n**3*c
    flops=blocks*df if p is None else early*df+(blocks-early)*p.flops(c)
    measured=timed(forward,validate=True) if depth==1 else timed(forward,1,0,True)
    return dict(**measured,tflops=flops/measured['ms']/1e9,flops=flops,
                near=None if p is None else p.np,early_ops=early)


@torch.inference_mode()
def run():
    roof()
    save()
    triton()
    save()
    for depth in (1,48):
        for dt in (torch.float16,torch.bfloat16):
            for n in ([256,512,1024,2048,4096,8192,16384] if depth==1 else [2048,4096,8192]):
                for method in ('dense','h2_r12','h2_r16','h2_adaptive'):
                    row=dict(depth=depth,n=n,method=method,dtype=str(dt),status='ok')
                    clean()
                    try:
                        row.update(bench(n,method,dt,depth))
                    except torch.cuda.OutOfMemoryError as e:
                        row.update(status='OOM',message=str(e)[:140],allocated_at_failure=torch.cuda.max_memory_allocated()/1e9)
                    except Exception as e:
                        row.update(status='error',message=str(e)[:400])
                        traceback.print_exc()
                    results['rows'].append(row)
                    save()
                    print('STUDY',n,method,dt,depth,row['status'],row.get('ms'),time.monotonic()-started,flush=True)


if __name__=='__main__':
    run()
