"""© 2026 Vlad-Andrei Pomirleanu. Matched CUDA stack replays."""
import gc,time,torch
from src.cuda_block import Packed,weights,dense
from src.frozen import save
from src.v6_real_ops import peel


def balanced_gemm(a,b,rank):
    # The packed coordinate system has one constant mode per leaf.
    # Project onto the global constant vector in this basis.
    def split(x):
        row=x[...,::rank].float().mean(-1,True)
        col=x[:,::rank,:].float().mean(-2,True)
        col[...,::rank]-=row[:,::rank,:].mean(-2,True)
        residual=x.clone()
        residual[...,::rank]=(x[...,::rank].float()-row).half()
        residual[:,::rank,:]=(residual[:,::rank,:].float()-col).half()
        return residual,row,col
    x,ar,ac=split(a)
    y,br,bc=split(b)
    result=(x@y.mT).float()
    result.add_((a.size(-1)//rank)*ar@br.mT)
    result[:,::rank,:]+=ac@b.float().mT
    result[...,::rank]+=a.float()@bc.mT
    result[:,::rank,::rank]-=ac@bc.mT
    return result


class Peeled(Packed):
    def contract(self,a,b,s,t):
        # Tiles have axes pair,channel,row,column. Include both near/far cross terms.
        q,r,m=self.q,self.r,self.m
        def encode(x,h):
            v=self.inv@h@self.inv.T
            hq=q.T@x
            projected=hq@q
            v[self.uv]=projected
            return v,hq,projected
        ca,la,ra=encode(a,s)
        cb,lb,rb=encode(b,t)
        def pack(c):
            return c.view(m,m,-1,r,r).permute(2,0,3,1,4).reshape(-1,m*r,m*r)
        c=balanced_gemm(pack(ca),pack(cb),r).view(-1,m,r,m,r).permute(1,3,0,2,4).reshape(m*m,-1,r,r)
        # Restore the inner-coordinate subspace omitted for two near operands.
        corr=(la-ra@q.T)[self.aa]@lb[self.bb].mT
        c.index_add_(0,self.dst,corr.float())
        y=q.float()@c[self.uv]@q.T.float()
        both=a[self.ta]@b[self.tb].mT
        y.index_add_(0,self.tc,(both-q@(q.T@both@q)@q.T).float())
        def mixed(x,px,other):
            z=(x@q-q@px)[self.ma]@other[self.mb].mT
            tmp=x.new_zeros(self.np,x.size(1),self.b,r)
            return tmp.index_add_(0,self.mc,z)@q.T
        y+=mixed(a,ra,cb)
        y+=mixed(b,rb,ca)[self.rev].mT
        return y.half(),(self.sub.float()@c@self.sub.T.float()).half()


def timed(fn):
    torch.cuda.synchronize()
    torch.cuda.reset_peak_memory_stats()
    a,b=torch.cuda.Event(enable_timing=True),torch.cuda.Event(enable_timing=True)
    a.record()
    result=fn()
    b.record()
    b.synchronize()
    return result,dict(ms=a.elapsed_time(b),gb=torch.cuda.max_memory_allocated()/1e9)


def reference_block(z,w,incoming,rows=128):
    # Row streaming only changes independent channel projections.
    from src.cuda_block import operands,update
    a,b=torch.empty_like(z),torch.empty_like(z)
    for i in range(0,len(z),rows):
        sl=slice(i,i+rows)
        a[sl],b[sl]=operands(z[sl],w)
    a,b=a.movedim(-1,0),b.movedim(-1,0)
    y=(a.mT@b if incoming else a@b.mT).movedim(0,-1)
    del a,b
    for i in range(0,len(z),rows):
        sl=slice(i,i+rows)
        z[sl]=update(z[sl],y[sl],w)
    return z


def low_memory(z,w,incoming,width=16):
    # Reuse the output buffer. Compute all channels before the output norm.
    from src.cuda_block import operands,update
    n,_,c=z.shape
    y=torch.empty_like(z)
    a=torch.empty((n,n,width),device=z.device,dtype=z.dtype)
    b=torch.empty_like(a)
    for h in range(0,c,width):
        proj=torch.cat([t[:,h:h+width] for t in w[0].chunk(4,-1)],1)
        for i in range(0,n,128):
            sl=slice(i,i+128)
            a[sl],b[sl]=operands(z[sl],[proj])
        left,right=a.movedim(-1,0),b.movedim(-1,0)
        if incoming:
            left,right=left.mT,right.mT
        for j in range(0,width,2):
            sl=slice(j,j+2)
            y[...,h+j:h+j+2]=(left[sl]@right[sl].mT).movedim(0,-1)
    del a,b,left,right
    for i in range(0,n,64):
        sl=slice(i,i+64)
        z[sl]=update(z[sl],y[sl],w)
    return z


def pair(n,method,early,stream=False):
    seed=101+n+{'h2_r12':12,'h2_r16':16,'h2_adaptive':24}[method]
    torch.manual_seed(seed)
    dtype=torch.float16
    w=[weights(128,'cuda',dtype) for _ in range(96)]
    r=16 if method=='h2_r16' else 12
    p=Packed(n,r,'cuda',dtype)
    q=Peeled(n,r,'cuda',dtype)
    def rand(*shape):
        return torch.randn(*shape,128,device='cuda',dtype=dtype)
    prefix=2*early if method=='h2_adaptive' else 0
    z=rand(n,n) if prefix else (rand(p.np,64,64),rand(p.m*p.m,r,r))
    info=dict(seed=seed,n=n,method=method)
    def pre(x):
        for i in range(prefix):
            x=dense(x,w[i],i%2)
        return p.compress(x)
    initial=z if prefix else None
    if prefix:
        z,info['prefix']=timed(lambda:pre(z))
    def stack(obj):
        state=z
        for i in range(prefix,96):
            state=obj.block(state,w[i],i%2)
        return state
    for name,obj in [('standard',p),('peel',q)]:
        state,info[name]=timed(lambda:stack(obj))
        info[name]['finite']=all(bool(torch.isfinite(y).all()) for x in state for y in x.split(16))
        if name=='standard':
            del state
    if info['peel']['finite']:
        try:
            fp=Packed(n,r,'cuda',torch.float32)
            x=initial.float() if prefix else fp.decode(tuple(t.float() for t in z))
            if stream:
                del z
                torch.cuda.empty_cache()
            ref_fn=low_memory if stream and n>=4096 else reference_block if stream else dense
            for i,wi in enumerate(w):
                x=ref_fn(x,[t.float() for t in wi],i%2)
            total=0.
            for j in range(0,128,8):
                est=fp.decode(tuple(t[...,j:j+8].float() for t in state))
                total=total+(est-x[...,j:j+8]).square().sum()
            err=total.sqrt()/x.norm()
            info['fp32_error']=float(err) if err.isfinite() else 'nonfinite'
        except torch.cuda.OutOfMemoryError:
            info['fp32_error']='OOM'
    return info


def speed(n,mode):
    from src.v6_flash import apply
    from src.v6_fb import shared
    import statistics
    torch.manual_seed(n)
    def rand(*shape):
        return torch.randn(*shape,device='cuda',dtype=torch.float16)
    q,k,v=[rand(n,1,n,32) for i in range(3)]
    q/=32**.5
    bias=rand(1,n,n)
    def op():
        return apply(q,k,v,bias) if mode=='flash' else shared(q,k,v,bias,32)
    warm=op()
    valid=all(bool(t.isfinite().all()) for t in warm.split(32))
    del warm
    trials=[timed(op)[1] for _ in range(3)]
    return dict(n=n,mode=mode,finite=valid,ms=statistics.median(x['ms'] for x in trials),
                gb=max(x['gb'] for x in trials),samples=trials)


@torch.inference_mode()
def benchmark(spec):
    torch.backends.cuda.matmul.allow_tf32=False
    results=[]
    def record(fn,**kw):
        gc.collect()
        torch.cuda.empty_cache()
        try:
            row=fn()
        except torch.cuda.OutOfMemoryError:
            row=dict(**kw,status='OOM')
        except Exception as e:
            row=dict(**kw,status=str(e)[:250])
        results.append(row)
        save('bench',results)
        print('STUDY',time.monotonic(),row,flush=True)
    if spec.get('speed'):
        for n in (256,512,1024,2048,4096,8192):
            for mode in ('flash','shared'):
                record(lambda:speed(n,mode),n=n,mode=mode)
    for n,method in spec.get('recover',spec['cases']):
        record(lambda:pair(n,method,spec['early'],'recover' in spec),n=n,method=method)
