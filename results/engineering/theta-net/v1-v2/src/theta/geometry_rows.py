# (c) 2026 Vlad-Andrei Pomirleanu
"""Row-local metric decoding, spring work and sparse observation reductions."""

from .streaming import rows


class EndpointTape:
    """Hold only named geometric interfaces, with one pullback per operation."""

    def __init__(self,mx):
        self.mx=mx
        self.ops=[]

    def append(self,x,y,pull):
        self.ops.append((x,y,pull))

    def pull(self,value,targets):
        mx=self.mx
        sums={id(value):mx.ones_like(value)}
        while self.ops:
            xs,ys,pull=self.ops.pop()
            cot=[sums.pop(id(y)) if id(y) in sums else mx.zeros_like(y) for y in ys]
            dx=pull(cot)
            for x,g in zip(xs,dx,strict=True):
                key=id(x)
                sums[key]=sums[key]+g if key in sums else g
            mx.eval(list(sums.values()))
            del xs,ys,pull,dx,cot,x,g
        if set(sums)!=set(map(id,targets)):
            raise ValueError("Disconnected metric interface")
        return [sums[id(v)] for v in targets]


def stage(o,op,*args):
    v=op(*args)
    tape=getattr(o,"endpoint_tape",None)
    if tape is not None:
        o.xp.eval(v)
        tape.append(args,(v,),lambda cot:o.xp.vjp(op,list(args),cot)[1])
    return v


def derivative(o,b,s,site,raw,weights,bias,cfg,target):
    """Trace a single metric operation at a time outside the row pullbacks."""
    from .model import geometry
    from .loss import loss
    if getattr(o,"endpoint_tape",None) is not None:
        raise ValueError("Reentrant metric solve")
    tape=EndpointTape(o.xp)
    o.endpoint_tape=tape
    try:
        out=geometry(o,weights,b,s,site,raw,bias,True,cfg,False)
        if target is None:
            value=stage(o,lambda x:(x*x).mean(),out["X"])
        else:
            value=loss(o,b,out,target,cfg.tile_rows)
    finally:
        o.endpoint_tape=None
    return value,tape.pull(value,(site,raw)),out


def inference(o,w,b,bias,cfg):
    """Evaluate every output in order with bounded endpoint work."""
    from .model import forward
    if getattr(o,"evaluate_endpoints",False):
        raise ValueError("Reentrant inference")
    o.evaluate_endpoints=True
    try:
        values=forward(o,w,b,bias,False,cfg)
        o.sync(values)
    finally:
        o.evaluate_endpoints=False
    return values


def graph(o,b,s,fields,cfg):
    """Share the same geometric program between the direct and staged derivatives."""
    from .config import LENGTH
    from .origami import woodbury
    from .spectral import spectral_seed
    from omega.geometry import torque,orient
    length=LENGTH["A"]
    d0=fields["d0"]

    def seed(metric,chi):
        x=b["initial"]
        if cfg.alpha>0.:
            x=spectral_seed(o,s,metric,x,cfg.alpha)
        x=orient(o,x,b["stars"],chi,b["star_valid"],length)
        action=torque(o,x,b["stars"],chi,b["star_valid"],length)
        return x+(-.22*length**2)*action

    def spring(x,work,root):
        force=work+cfg.tether*(root-x)
        return x+.69*woodbury(o,b["wood"],force[None])[0]

    root=x=stage(o,seed,d0,fields["chi"])
    for _ in range(cfg.iterations):
        work=force(o,b,s,x,d0,fields["confidence"],fields["elastic"],cfg)
        x=stage(o,spring,x,work,root)
    x=refine(o,b,s,x,d0,cfg)
    return dict(X=stage(o,lambda y:y-y.mean(0),x),**fields)


def add_slots(x):
    """Fixed binary tree on the sixteen physical slots, independent of the tile height."""
    if x.shape[1] != 16:
        raise ValueError("Invalid physical row")
    for h in (8,4,2,1):
        x = x[:,:h] + x[:,h:]
    return x[:,0]


def endpoint_map(o, b, s, tile_rows, inputs, apply):
    """Regenerate remote endpoints for the adjoint. A reverse star owns each gradient."""
    from .model import channels
    xp = o.xp
    n = len(inputs[0])
    cuts = tuple(rows(n,tile_rows))

    def join(parts):
        if len(parts)==1:
            return parts[0]
        return tuple(o.cat(x,0) for x in zip(*parts,strict=True))

    def args(sl,fields):
        x = fields[0]
        j = b["col"][sl]
        other = x[j]
        a = s.layout.a
        other = o.cat((other[:,:a],xp.where(s.valid[sl,...,None],other[:,a:],0.)),1)
        return x[sl],other,*(z[sl] for z in fields[1:])

    tape=getattr(o,'endpoint_tape',None)
    if o.is_torch or (len(cuts)==1 and tape is None):
        if len(cuts)==1 or (o.is_torch and any(x.requires_grad for x in inputs)):
            other = channels(o,s,inputs[0])
            return join([apply(sl,inputs[0][sl],other[sl],*(v[sl] for v in inputs[1:])) for sl in cuts])
        return join([apply(sl,*args(sl,inputs)) for sl in cuts])

    scheduled=tape is not None or getattr(o,"evaluate_endpoints",False)
    def commit(parts,tensors):
        if scheduled:
            xp.async_eval(tensors)
            if parts:
                xp.eval(parts[-1])
        parts.append(tensors)

    def forward(*fields):
        parts = []
        for sl in cuts:
            y = apply(sl,*args(sl,fields))
            commit(parts,y)
        return join(parts)

    def backward(fields,grad,y):
        cot = (grad,) if isinstance(grad,xp.array) else grad
        parts = []
        for sl in cuts:
            _,v = xp.vjp(lambda *z:apply(sl,*z),list(args(sl,fields)),[g[sl] for g in cot])
            commit(parts,v)
        direct,remote,*other = join(parts)
        _,(scatter,) = xp.vjp(lambda z:channels(o,s,z),[fields[0]],[remote])
        return direct+scatter,*other
    if scheduled:
        result=forward(*inputs)
        xp.eval(result)
        if tape is not None:
            tape.append(inputs,result,lambda cot:backward(inputs,cot,None))
        return result
    fn = xp.custom_function(forward)
    fn.vjp(backward)
    result = fn(*inputs)
    return (result,) if isinstance(result,xp.array) else result


def decode(o,b,s,site,raw,prior,cfg):
    from .model import pair_fields
    task = b["task"]
    keys = ("d0","d1","P","confidence","elastic","chi")
    names = ("prior","local","bond")
    if task=="R1":
        keys += ("log_ratio","global_chi")
        names += ("log_prior","center")

    def apply(sl,x,other,z):
        obs = {k:b[k][sl] for k in names}
        obs["task"] = task
        value = pair_fields(o,obs,x,other,z,prior)
        return tuple(value[k] for k in keys)
    return dict(zip(keys,endpoint_map(o,b,s,cfg.tile_rows,(site,raw),apply),strict=True))


def force(o,b,s,x,d0,confidence,elastic,cfg):
    from omega.ops import norm
    xp = o.xp
    def apply(sl,v,other,metric,q,compliance):
        delta = v[:,None] - other
        r = norm(o,delta,1.)
        stiffness = 3.1*q/(16.*(1.+(metric/7.)**2))+.53*compliance*b["local"][sl]
        u = (metric*metric+1.)/(r*r)
        sign = 1.20/r - 1.
        cap = .17*(sign+xp.sqrt(sign*sign+.01))*o.float(~b["bond"][sl])
        w = o.float(b["keep"][sl]) * (stiffness*(u-1.)/(.82*u+1.18)+cap)
        return (add_slots(delta*w[...,None]),)
    return endpoint_map(o,b,s,cfg.tile_rows,(x,d0,confidence,elastic),apply)[0]


def refine(o,b,s,x,d0,cfg):
    from omega.ops import norm
    xp = o.xp
    idx = o.ids(len(x))
    def apply(sl,v,other,metric):
        gap = xp.abs(idx[sl,None]-b["col"][sl])
        live = (gap>0) & (gap<=4) & b["keep"][sl]
        target = xp.where(b["local"][sl]>0,b["prior"][sl],.94*metric)
        stiffness = o.float(live)*xp.where(gap==1,.185,.054)
        vec = v[:,None]-other
        r = norm(o,vec,.81)
        w = stiffness*(xp.sqrt(target*target+.81)/r-1.)
        z = 1.09/r-1.
        w = w+.05*o.float(live & (gap>1))*(z+xp.sqrt(z*z+.0064))
        return (v+add_slots(vec*w[...,None]),)
    for _ in range(2):
        x = endpoint_map(o,b,s,cfg.tile_rows,(x,d0),apply)[0]
    return x


def objective(o,b,out,y,length,tile_rows):
    from .loss import rigid
    from .sheaf import support
    xp = o.xp
    s = support(o,b)
    x = out["X"]
    def apply(sl,v,other,d0,prob):
        diff = v[:,None]-other
        sq = diff*diff
        r = xp.sqrt(sq[...,:3].sum(-1)+1.e-6)
        d = xp.sqrt(sq[...,3:].sum(-1)+1.e-6)
        mask = o.float(b["keep"][sl])
        shape = xp.sqrt(((d-d0)/length)**2+.04)
        err = xp.sqrt(((d-r)/length)**2+.04)
        contact = o.float(d<8.)
        binary = -contact*xp.log(prob)-(1.-contact)*xp.log1p(-prob)
        return tuple(add_slots(t*mask) for t in (shape,err,binary))
    combined=stage(o,lambda v:o.cat((v,y),1),x)
    values = endpoint_map(o,b,s,tile_rows,(combined,out["d0"],out["P"]),apply)
    count = o.float(b["keep"]).sum()+1.e-6
    def total(z,*terms):
        shape,err,binary = (t.sum()/count for t in terms)
        return .25*shape+.13*err+.67*rigid(o,z,y,b["task"]!="A")/length+.24*binary
    return stage(o,total,x,*values)

