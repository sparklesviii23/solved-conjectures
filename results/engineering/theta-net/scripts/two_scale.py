# (c) 2026 Vlad-Andrei Pomirleanu
"""Dense verification of the same regularized decomposition used by the trunk."""

from dataclasses import replace
import numpy as np
from theta.config import Config
from theta.multigrid import plan, decompose, restricted
from theta.sheaf import contractions
from hierarchy_check import relative


def structure(n,local):
    cfg = replace(Config(),local_pivots=local)
    layout = replace(cfg.layout(n), k=4, folded=False)
    g = np.arange(8,dtype=np.int32)
    l = 64*np.arange(n//64,dtype=np.int32)[:,None]+8+np.arange(local,dtype=np.int32)
    v = np.ones_like(l,bool)
    f = np.ones(n,bool)
    f[g] = False
    # Matched masks exclude both anchor sets for either representation.
    live = np.arange(n).reshape(-1,64)[:,12:60].astype(np.int32)
    nbr = np.full((n,4),-1,np.int32)
    edges = [np.roll(live,delta,axis) for delta,axis in ((1,1),(-1,1),(1,0),(-1,0))]
    nbr[live.ravel()] = np.column_stack([e.ravel() for e in edges])
    return cfg,dict(layout=layout,piv=g,nbr=nbr,lp=l,lv=v,free=f)


def sample(matrix,meta):
    n = len(matrix)
    l = meta["lp"]
    ids = np.arange(n)[:,None]
    col = np.column_stack((np.broadcast_to(meta["piv"],(n,8)),l[ids[:,0]//64]))
    mask = col!=ids
    idx = meta["nbr"]
    return np.column_stack((matrix[ids,col]*mask,matrix[col,ids]*mask,matrix[ids,idx]*(idx>=0)))


def planted(seed,n=2048,noise=.002):
    if n%64:
        raise ValueError("A planted block must be complete")
    rng = np.random.default_rng(seed)
    q = np.arange(n)
    out = []
    for trial in range(2):
        u,v = (.16*rng.standard_normal((n,8)) for _ in range(2))
        u[:8] = np.eye(8)
        v[:8] = np.roll(np.eye(8),trial+1,axis=0)
        data = (u @ v.T).astype("f")
        for start in range(0,n,64):
            cut = slice(start,start+64)
            x,y = (.68*rng.standard_normal((64,4)) for _ in range(2))
            if start == 0:
                x[:8]=0
                y[:8]=0
            x[8:12]=2.*np.eye(4)
            y[8:12]=2.*np.roll(np.eye(4),trial+1,axis=0)
            data[cut,cut]+=x@y.T
        outside = q[(q%64>=12)&(q%64<60)]
        data[outside,(outside+64)%n]+=.45*rng.standard_normal(len(outside))
        data += noise*rng.standard_normal((n,n),dtype="f")
        out.append(data)
    return out


def evaluate(o,seed=13,n=2048,certificate=False):
    return examine(o,seed,planted(seed,n),structure,certificate)


def examine(o,seed,data,make_structure,certificate=False):
    import product_bound as bound
    n=len(data[0])
    if certificate:
        oracle=bound.start(data)
    truth = data[0] @ data[1].T
    results = {}
    for local in (0,4):
        cfg,meta=make_structure(n,local)
        s=plan(o,o.convert(meta))
        slots = [sample(a,meta) for a in data]
        z=o.array(np.stack([slots[0]]*4+[slots[1]]*4,axis=2))
        u,v,x,y,r,_=decompose(o,z,s,cfg,contractions(o,s,cfg)[0])
        approx=[]
        witnesses=[]
        correlations=[]
        eps=[]
        i,t=np.nonzero(meta["nbr"]>=0)
        j=meta["nbr"][i,t]
        for k in (0,4):
            gu,gv=o.numpy(u)[:,k],o.numpy(v)[:,k]
            g=gu @ gv.T
            xx=yy=None
            l=np.zeros_like(g)
            if local:
                xx,yy=o.numpy(x)[:,k],o.numpy(y)[:,k]
                for a in range(0,n,64):
                    cut=slice(a,a+64)
                    l[cut,cut]=xx[cut] @ yy[cut].T
            a=np.zeros_like(g)
            a[i,j]=o.numpy(r)[i,t,k]
            if local:
                for left,right in ((g,l),(g,a),(l,a)):
                    num=abs((left*right).sum(dtype="d"))
                    correlations.append(float(num/(np.linalg.norm(left)*np.linalg.norm(right))))
            if certificate:
                witnesses.append(bound.represented(gu,gv,xx,yy,a))
            pred=g+l+a
            approx.append(pred)
            eps.append(float(np.max(abs(pred[i,j]-data[k//4][i,j]))))
        product=approx[0] @ approx[1].T
        err=relative(product,truth)
        key="two_level" if local else "flat"
        results[key]=err
        if certificate:
            bound.add(oracle,key,witnesses,product)
        if local:
            expected=sample(product,meta)
            h=s.layout.a
            live=sample(np.ones_like(product),meta)
            out=o.numpy(restricted(o,z[...,:4],z[...,4:],s,cfg))[...,0]
            results.update(scaled_inner_products=correlations,
                           interpolation=max(eps),contracted=relative(out*live,expected))
    if certificate:
        results['enclosure']=bound.finish(oracle)
    return dict(order=n,seed=seed,ratio=results["flat"]/results["two_level"],**results)


def reduce_fp32(a,modulus):
    """Map the exact finite binary values into an odd residue ring."""
    if a.dtype!=np.float32 or not np.isfinite(a).all() or modulus%2!=1 or not 1<modulus<65536:
        raise ValueError("Invalid input to the dyadic rank test")
    bits = a.view(np.uint32)
    exp = ((bits>>23)&255).astype(np.int32)
    powers = np.array([pow(2,max(i,1)-150,modulus) for i in range(256)],dtype=np.int64)
    mant = (bits&0x7fffff).astype(np.int64)+(exp!=0)*0x800000
    return ((1-2*(bits>>31).astype(np.int64))*mant*powers[exp])%modulus


def determinant4(a,modulus):
    """Evaluate the alternating sum with bounded integer products."""
    from itertools import permutations
    if a.shape[-2:]!=(4,4) or a.dtype!=np.int64 or not 1<modulus<65536:
        raise ValueError("Invalid four-column determinant")
    total = np.zeros(a.shape[:-2],np.int64)
    for p in permutations(range(4)):
        sign = (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        term = sign
        for i,j in enumerate(p):
            term = (term*a[...,i,j])%modulus
        total += term
    return total%modulus


def triangle_rank(x,y,anchors,nbr,cutoff=1.e-5):
    """Bound the full triangle by restricting both sides to residual-free rows."""
    if (nbr[anchors]>=0).any() or np.unique(anchors).size!=anchors.size:
        raise ValueError("Each witness row must be distinct and free of residuals")
    x = x[anchors].transpose(0,2,1,3)
    y = y.reshape(-1,64,8,4).transpose(0,2,1,3)
    def product(a,b,modulus=None):
        def mm(u,v):
            z = u@v
            return z if modulus is None else z%modulus
        m = mm(b[:,:4].swapaxes(-1,-2),b[:,4:])
        return mm(mm(a[:,:4],m),a[:,4:].swapaxes(-1,-2))
    sv = np.linalg.svd(product(x,y),compute_uv=False)
    threshold = cutoff*sv.max((0,2))
    live = (sv>threshold[None,:,None]).sum((0,2))
    prime = 65521
    det = determinant4(product(reduce_fp32(x,prime),reduce_fp32(y,prime),prime),prime)
    full = (det!=0).sum(0)
    return dict(block_count=len(x),cutoffs=threshold.tolist(),restricted_counts=live.tolist(),
                numerical_lower=int(live.min()-16),modulus=prime,nonzero=full.tolist(),
                exact_lower=int(4*full.min()-16),rank_cost=16)


def rank(o,n=32768):
    cfg,meta=structure(n,4)
    s=plan(o,o.convert(meta))
    z=np.random.default_rng(625).standard_normal((n,28,8),dtype="f")
    _,_,x,y,_,_=decompose(o,o.array(z),s,cfg,contractions(o,s,cfg)[0])
    x,y = o.numpy(x),o.numpy(y)
    def qr(t):
        return np.linalg.qr(t.reshape(-1,64,8,4).transpose(0,2,1,3),mode="r")
    singular=np.linalg.svd(qr(x)@qr(y).swapaxes(-1,-2),compute_uv=False)
    live=(singular>1.e-5*singular.max((0,2))[None,:,None]).sum((0,2))
    return dict(order=n,leaf_ranks=live.tolist(),minimum=int(live.min()-cfg.pivots),
                cutoff=1.e-5,global_rank_limit=cfg.pivots,
                product=triangle_rank(x,y,meta["lp"],meta["nbr"]))



def interior_rank(x,y,residual,nbr,cutoff=1.e-5):
    """Compress the triangle to rows whose entire nonglobal support is in the same leaf."""
    n=len(x)
    if n%64 or x.shape!=(n,8,4):
        raise ValueError("Invalid rank witness")
    # Keep up to sixteen sites per leaf. Missing sites have zero rows.
    mask=np.all((nbr<0)|(nbr//64==np.arange(n)[:,None]//64),1)
    count=mask.reshape(-1,64).sum(1)
    ids=np.argsort(~mask.reshape(-1,64),kind="stable")[:,:16]
    keep=np.arange(16)[None]<count[:,None]
    sites=ids+64*np.arange(len(count))[:,None]
    fields=x[sites].transpose(0,2,1,3)@y.reshape(-1,64,8,4).transpose(0,2,3,1)
    i,j,k=np.nonzero((nbr[sites]>=0)&keep[...,None])
    fields[i,:,j,nbr[sites[i,j],k]%64]+=residual[sites[i,j],k,:]
    fields*=keep[:,None,:,None]
    t=fields[:,:4]@fields[:,4:].swapaxes(-1,-2)
    sv=np.linalg.svd(t,compute_uv=False)
    threshold=cutoff*sv.max((0,2))
    live=(sv>threshold[None,:,None]).sum((0,2))
    def qr(t):
        return np.linalg.qr(t.reshape(-1,64,8,4).transpose(0,2,1,3),mode="r")
    xx,yy=qr(x),qr(y)
    local=xx[:,:4]@yy[:,:4].swapaxes(-1,-2)@yy[:,4:]@xx[:,4:].swapaxes(-1,-2)
    sl=np.linalg.svd(local,compute_uv=False)
    plain=(sl>cutoff*sl.max((0,2))[None,:,None]).sum((0,2))
    return dict(order=n,cap=16,kept=int(keep.sum()),minimum_sites=int(count.min()),
                counts=live.tolist(),cutoffs=threshold.tolist(),lower=int(live.min()-16),
                local_counts=plain.tolist(),rank_cost=16)



def graph_rank(o,n=32768,cfg=Config(),seed=0):
    """Measure the first triangle on the initialized, unlabeled graph benchmark."""
    from theta.model import preprocess,initialize
    from theta.streaming import embeddings,packed_signal,rows
    from extreme import make
    b=preprocess(o,make(n))
    w=o.convert(initialize(seed))
    s=plan(o,b)
    h,_=embeddings(o,b,s,w,cfg)
    o.sync(h)
    parts=[]
    for sl in rows(n,cfg.tile_rows):
        z,attended,ab=packed_signal(o,h[sl],b["valid"][sl],w,0,cfg)
        o.sync(ab)
        parts.append(ab)
        del z,attended,ab
    summary=o.cat(parts,0)
    kernels=contractions(o,s,cfg)
    if o.device=="metal":
        from theta.metal_v2 import cross_fields
        from theta.multigrid import decompose_fields
        fields=cross_fields(summary,s)
        a,v,x,y,r,_=decompose_fields(o,fields,s,cfg,kernels[0])
    else:
        def unfold(z):
            return o.cat((z[:,:12,:4],z[:,:12,4:],z[:,12:,:4]),1)
        u,bv=unfold(summary[...,:8]),unfold(summary[...,8:])
        a,v,x,y,r,_=decompose(o,o.cat((u,bv)),s,cfg,kernels[0])
    x,y,r,nbr,lp=map(o.numpy,(x,y,r,b["nbr"],s.lp))
    return dict(order=n,seed=seed,stage=0,anchor=triangle_rank(x,y,lp,nbr),
                interior=interior_rank(x,y,r,nbr))

