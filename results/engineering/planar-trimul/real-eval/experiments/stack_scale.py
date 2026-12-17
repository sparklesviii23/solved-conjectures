"""© 2026 Vlad-Andrei Pomirleanu. Matched FP16 stack sensitivity to contraction range."""
import gc,time,json
from pathlib import Path
import torch
import src.cuda_block as cb
from torch.nn.functional import layer_norm

standard=cb.update
scale=8


def rescaled_update(z,y,w):
    shape=(z.shape[-1],)
    return z+(layer_norm(z,shape)@w[1]).sigmoid()*(layer_norm(y,shape,eps=1.e-5/scale**4)@w[2])


class Scaled(cb.Packed):
    def contract(self,a,b,s,t):
        return super().contract(a/scale,b/scale,s/scale,t/scale)


def pair(n,method,early):
    seed=101+n+{'h2_r12':12,'h2_r16':16,'h2_adaptive':24}[method]
    torch.manual_seed(seed)
    dtype=torch.float16
    w=[cb.weights(128,'cuda',dtype) for _ in range(96)]
    r=16 if method=='h2_r16' else 12
    p=cb.Packed(n,r,'cuda',dtype)
    q=Scaled(n,r,'cuda',dtype)
    assert torch.equal(p.uv,q.uv)
    def rand(*shape):
        return torch.randn(*shape,128,device='cuda',dtype=dtype)
    prefix=2*early if method=='h2_adaptive' else 0
    z=rand(n,n) if prefix else (rand(p.np,64,64),rand(p.m*p.m,r,r))
    info=dict(seed=seed,n=n,method=method)
    # Share the entire dense prefix to isolate the packed calculation.
    torch.cuda.synchronize()
    start=time.perf_counter()
    if prefix:
        for i in range(prefix):
            z=cb.dense(z,w[i],i%2)
        z=p.compress(z)
    torch.cuda.synchronize()
    info['prefix_ms']=1000*(time.perf_counter()-start)
    for name,obj,fn in [('unscaled',p,standard),('scaled',q,rescaled_update)]:
        cb.update=fn
        state=z
        torch.cuda.synchronize()
        torch.cuda.reset_peak_memory_stats()
        a,b=torch.cuda.Event(enable_timing=True),torch.cuda.Event(enable_timing=True)
        a.record()
        for i in range(prefix,96):
            state=obj.block(state,w[i],i%2)
        b.record()
        b.synchronize()
        peak=torch.cuda.max_memory_allocated()/1.e9
        info[name]=dict(ms=a.elapsed_time(b),gb=peak,finite=all(bool(torch.isfinite(y).all()) for x in state for y in x.split(16)))
        del state
    return info


@torch.inference_mode()
def run():
    spec=json.load(open('spec.json'))
    rows=[]
    for n,method in spec['cases']:
        gc.collect()
        torch.cuda.empty_cache()
        try:
            row=pair(n,method,spec['early'])
        except torch.cuda.OutOfMemoryError:
            row=dict(n=n,method=method,status='OOM')
        finally:
            cb.update=standard
        rows.append(row)
        print('STUDY',row,flush=True)
        tmp=Path('out/scale.tmp')
        tmp.write_text(json.dumps(rows,indent=2))
        tmp.replace('out/scale.json')


if __name__=='__main__':
    run()
