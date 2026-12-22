# (c) 2026 Vlad-Andrei Pomirleanu
"""Integer shear transport with a terminal-state reverse pass and bounded row sweeps."""

from omega.dyadic import decode, encode, exponent
from .flow import layers, force, drift, _vjp, drift_adjoint, full_panel


def rows(n, tile_rows):
    """Contiguous, non-overlapping intervals. A zero width requests one interval."""
    if n < 1 or tile_rows < 0:
        raise ValueError("Invalid row interval")
    span = tile_rows or n
    for start in range(0, n, span):
        yield slice(start, min(n, start + span))


def grid(o, z, cfg):
    if o.device=="metal" and z.ndim==3 and z.shape[-1]==64 and cfg.width==32:
        from .metal_v2 import exponents
        return exponents(z)
    return tuple(
        o.clip(exponent(o, part), 1, 128) for part in (z[..., : cfg.width], z[..., cfg.width :])
    )


def shift(o, value, step, reverse=False):
    """The owned Torch word buffer can change in place. MLX can donate a dead input."""
    if value.dtype != o.i64 or step.dtype != o.i64:
        raise ValueError("A signed word needs 64 bits")
    if o.is_torch:
        if reverse:
            return value.sub_(step)
        return value.add_(step)
    return value - step if reverse else value + step


def pack_state(o, z, cfg, exponents=None):
    eq, ep = grid(o, z, cfg) if exponents is None else exponents
    q = encode(o, z[..., : cfg.width], eq, cfg.bits)
    p = encode(o, z[..., cfg.width :], ep, cfg.bits)
    return q, p, eq, ep


def step_state(o, state, drive, params, cfg, invert=False):
    """Consume two owned word buffers. No shear history is returned."""
    q, p, eq, ep = state
    bits = cfg.bits
    if invert:
        for a, b, w, c in reversed(layers(params)):
            dq = drift(o, decode(o, p, ep, bits), w, c, cfg)
            q = shift(o, q, encode(o, dq, eq, bits), True)
            dp = force(o, decode(o, q, eq, bits), drive, a, b)
            p = shift(o, p, encode(o, dp, ep, bits), True)
    else:
        for a, b, w, c in layers(params):
            dp = force(o, decode(o, q, eq, bits), drive, a, b)
            p = shift(o, p, encode(o, dp, ep, bits))
            dq = drift(o, decode(o, p, ep, bits), w, c, cfg)
            q = shift(o, q, encode(o, dq, eq, bits))
    return q, p, eq, ep


def terminal(o, z, drive, params, cfg, exponents=None):
    return step_state(o, pack_state(o, z, cfg, exponents), drive, params, cfg)


def decoded(o, state, cfg):
    q, p, eq, ep = state
    return o.cat((decode(o, q, eq, cfg.bits), decode(o, p, ep, cfg.bits)))


def reverse(o, state, drive, params, dz, cfg):
    """Reconstruct the arguments of each local derivative before the next subtraction."""
    q, p, eq, ep = state
    if o.is_torch:
        # Keep the saved terminal state reusable by a second derivative query.
        q, p = q.clone(), p.clone()
    bits = cfg.bits
    dq, dp = dz[..., : cfg.width], dz[..., cfg.width :]
    dd = None
    grads = []
    for a, b, w, c in reversed(layers(params)):
        y, (gp, gw, gc) = drift_adjoint(o, decode(o, p, ep, bits), w, c, dq, cfg)
        q = shift(o, q, encode(o, y, eq, bits), True)
        dp = dp + gp
        u, (gq, gd, ga, gb) = _vjp(
            o,
            lambda qq, d, aa, bb: force(o, qq, d, aa, bb),
            (decode(o, q, eq, bits), drive, a, b),
            dp,
        )
        p = shift(o, p, encode(o, u, ep, bits), True)
        dq = dq + gq
        dd = gd if dd is None else dd + gd
        grads[0:0] = [ga, gb, gw, gc]
    return (o.cat((dq, dp)), dd, *grads)


def reversible(o, z, drive, params, cfg, exponents=None):
    """The retained integer state consists of two final words per channel and two exponents."""
    if not params or len(params) % 4:
        raise ValueError("Missing or incomplete shear")
    if o.device == "metal" and len(params) == 8 and cfg.width == 32 and cfg.expansion == 2:
        from .metal_shear import shear
        exps = grid(o, z, cfg) if exponents is None else exponents
        if z.size % 512 == 0:
            return shear(o, z, drive, params, cfg, exps)
        size = z.size // 64
        pad = -size % 8
        pos = o.cat((z.reshape(-1,64), o.zeros((pad,64))), 0)
        dr = o.cat((drive.reshape(-1,32), o.zeros((pad,32))), 0)
        y = shear(o, pos.reshape(-1,8,64), dr.reshape(-1,8,32), params, cfg, exps)
        return y.reshape(-1,64)[:size].reshape(z.shape)
    if o.is_torch:

        class Stack(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, x, d, *args):
                state = terminal(o, x, d, args, cfg, exponents)
                ctx.save_for_backward(*state, d, *args)
                return decoded(o, state, cfg)

            @staticmethod
            def backward(ctx, seed):
                data = ctx.saved_tensors
                return reverse(o, data[:4], data[4], data[5:], seed, cfg)

        return Stack.apply(z, drive, *params)
    mx = o.xp

    @mx.custom_function
    def stack(x, d, *args):
        state = terminal(o, x, d, args, cfg, exponents)
        return (decoded(o, state, cfg), *state)

    @stack.vjp
    def pull(primals, cotangents, outputs):
        return reverse(o, outputs[1:], primals[1], primals[2:], cotangents[0], cfg)

    return stack(z, drive, *params)[0]


def stream(o, z, drive, params, cfg, tile_rows):
    """Determine the exponents before any row partition."""
    exps = grid(o, z, cfg)
    blocks = [reversible(o, z[sl], drive[sl], params, cfg, exps) for sl in rows(len(z), tile_rows)]
    return blocks[0] if len(blocks) == 1 else o.cat(blocks, 0)

class RowTape:
    """A first-order tape of evaluated interface fields, external to each MLX trace."""
    def __init__(self, mx, weights):
        self.mx = mx
        self.steps = []
        self.tags = {id(v): k for k, v in weights.items()}
        self.index = 0

    def append(self, xs, ys, adjoint):
        keys = tuple(self.tags.get(id(v)) for v in xs)
        out = []
        for v in ys:
            self.index += 1
            self.tags[id(v)] = self.index
            out.append(self.index)
        self.steps.append((keys, out, adjoint))

    def pull(self, ys, seeds):
        adj = {self.tags[id(v)]: g for v, g in zip(ys, seeds, strict=True)}
        while self.steps:
            keys, out, fn = self.steps.pop()
            cot = tuple(adj.pop(i) for i in out)
            grads = fn(cot)
            for key, g in zip(keys, grads, strict=True):
                if key is not None:
                    adj[key] = g if key not in adj else adj[key] + g
            self.mx.eval(list(adj.values()))
            del cot, grads, g, fn
        return adj


def interface(o, fn, x, pull=None):
    """Apply a global compact contraction or an exact permutation."""
    tape = getattr(o, "row_tape", None)
    if tape is None:
        return fn(x)
    mx = o.xp
    y = fn(x)
    mx.eval(y)
    if pull is None:
        def adjoint(g):
            _, (v,) = mx.vjp(fn, [x], list(g))
            mx.eval(v)
            return (v,)
    else:
        def adjoint(g):
            return (pull(g[0]),)
    tape.append((x,), (y,), adjoint)
    return y


def value_grad(o, b, weights, target, bias, cfg, keep=False):
    """Schedule each primal and cotangent tile outside all other differentiation traces."""
    from .sheaf import support
    from .loss import loss
    from .model import geometry

    if getattr(o, "row_tape", None) is not None:
        raise RuntimeError("Nested streaming solve")
    mx = o.xp
    tape = RowTape(mx, weights)
    o.row_tape = tape
    try:
        s = support(o, b)
        _, site, raw = packed_trunk(o, weights, b, s, cfg)
    finally:
        o.row_tape = None
    def objective(x, z):
        out = geometry(o, weights, b, s, x, z, bias, True, cfg, False)
        return (out["X"] ** 2).mean() if target is None else loss(o, b, out, target,cfg.tile_rows)
    if b["task"]=="A" and b["layout"].folded:
        from .geometry_rows import derivative
        val,seeds,out=derivative(o,b,s,site,raw,weights,bias,cfg,target)
    else:
        val, seeds = mx.value_and_grad(objective, argnums=(0, 1))(site, raw)
        mx.eval(val, seeds)
        if keep:
            out=geometry(o,weights,b,s,site,raw,bias,True,cfg,False)
    if not keep and b["task"]=="A":
        out=None
    grads = tape.pull((site, raw), seeds)
    if set(grads) != set(weights):
        raise ValueError("Incomplete parameter adjoint")
    result={k:grads[k] for k in weights}
    return (val,result,out) if keep else (val,result)


def tile_sum(old,partial,error,compensate):
    """Update shared parameter sums with one FP32 rounding correction per component."""
    if old is None:
        return partial,()
    if not compensate:
        return tuple(a+b for a,b in zip(old,partial,strict=True)),()
    term=tuple(a-b for a,b in zip(partial,error,strict=True)) if error else partial
    total=tuple(a+b for a,b in zip(old,term,strict=True))
    correction=tuple((a-b)-c for a,b,c in zip(total,old,term,strict=True))
    return total,correction


def sweep(o, kernel, inputs, weights, tile_rows, local=False):
    """Run a row map and its transpose, retaining only interface fields.

    Inputs partition on their first axis. Weights are shared. Constant geometry
    stays in the closure. Each tile returns a tuple of contiguous row fields.
    """
    n = len(inputs[0])
    cuts = tuple(rows(n, tile_rows))
    keys = tuple(weights)
    size = len(inputs)
    values = (*inputs, *weights.values())

    def call(sl, data):
        return kernel(sl, *data[:size], dict(zip(keys, data[size:], strict=True)))

    def read(sl, data):
        return (*(v[sl] for v in data[:size]), *data[size:])

    def join(parts):
        if len(parts) == 1:
            return parts[0]
        return tuple(o.cat(cols, 0) for cols in zip(*parts, strict=True))

    tape = getattr(o, "row_tape", None)
    if tape is None and (o.device=="cpu" or (n <= 4096 and not local)):
        return join([call(sl, read(sl, values)) for sl in cuts])
    mx = o.xp

    def forward(*data):
        parts = []
        for sl in cuts:
            result = call(sl, read(sl, data))
            if len(cuts)>1 and n>4096:
                mx.async_eval(result)
                if parts:
                    mx.eval(parts[-1])
            else:
                mx.eval(result)
            parts.append(result)
        output = join(parts)
        mx.eval(output)
        return output

    def backward(primals, cotangents, _outputs):
        blocks = []
        grad = None
        correction=()
        for sl in cuts:
            cot = (cotangents,) if isinstance(cotangents, mx.array) else cotangents
            seed = [v[sl] for v in cot]
            args = list(read(sl, primals))
            _, adj = mx.vjp(lambda *xs: call(sl, xs), args, seed)
            tail = adj[size:]
            grad,correction=tile_sum(grad,tail,correction,len(cuts)>16)
            part = adj[:size]
            if len(cuts)>1 and n>4096:
                mx.async_eval(part, grad, *correction)
                if blocks:
                    mx.eval(blocks[-1])
            else:
                mx.eval(part, grad, *correction)
            blocks.append(part)
        out = (*join(blocks), *grad)
        mx.eval(out)
        return out

    if tape is not None:
        result = forward(*values)
        tape.append(values, result, lambda cot: backward(values, cot, None))
        return result
    fn = mx.custom_function(forward)
    fn.vjp(backward)
    result = fn(*values)
    return (result,) if isinstance(result, mx.array) else result


def row_mean(o, h, valid):
    """Exact integer sums on a grid shared within each (row, channel)."""
    from omega.pairs import _vjp1

    live = valid[..., None]

    def reduce(x):
        if o.device == "metal":
            from .metal_v2 import average
            return average(x, valid)
        raw = o.xp.where(live, o.view(x, o.i32), 0)
        norm = raw & 0x7FFFFFFF
        top = norm.amax(1) if o.is_torch else norm.max(1)
        e = o.clip((top >> 23) - 126, 1, 128)
        acc = encode(o, o.view(raw, o.fp), e[:, None], 30).sum(1)
        count = o.clip(o.cast(valid, o.i64).sum(1), 1, h.shape[1])[:, None]
        mag = o.xp.abs(acc)
        whole = mag // count
        rest = 2 * (mag - whole * count)
        up = (rest > count) | ((rest == count) & ((whole & 1) != 0))
        v = whole + o.cast(up, o.i64)
        return decode(o, o.xp.where(acc < 0, -v, v), e, 30)

    def adjoint(g):
        count = o.clip(o.float(valid).sum(1), 1., float(h.shape[1]))
        return o.xp.where(live, g[:, None] / count[:, None, None], 0.)

    return _vjp1(o, h, reduce, adjoint)


def selection(w, *names):
    return {key: w[key] for key in names}


def transpose_packed(o, h, s, oriented=True):
    """Reverse both represented directions by an involution of the packed slots."""
    if o.device=="metal":
        from .metal_v2 import permutation
        return permutation(h,s,oriented)
    from omega.pairs import reverse_edges
    a = s.layout.a
    x = h[:, :a]
    if oriented:
        width = x.shape[-1] // 2
        x = o.cat((x[..., width:], x[..., :width]))
    return o.cat((x, reverse_edges(o, h[:, a:], s)), 1)


def product(o, b, s, summary, cfg):
    """Unfold the eight band channels and evaluate the global and leaf contractions."""
    from .multigrid import restricted
    a = s.layout.a
    def evaluate(x):
        def unfold(z):
            return o.cat((z[:, :a, :4], z[:, :a, 4:], z[:, a:, :4]), 1)
        if o.device=="metal" and s.layout.local:
            from .metal_v2 import cross_fields
            from .multigrid import decompose_fields,compose
            from .sheaf import contractions
            kernels = contractions(o,s,cfg)
            fields = cross_fields(x,s)
            factors = decompose_fields(o,fields,s,cfg,kernels[0])
            y = compose(o,s,kernels,4,factors)
        else:
            u = unfold(x[..., :8])
            v = unfold(x[..., 8:])
            y = restricted(o, u, v, s, cfg)
        return o.cat((0.5 * (y[:, :a] + y[:, a:2*a]), y[:, 2*a:]), 1)
    def junction(cot):
        from .metal_v2 import cross_fields
        from .multigrid import decompose_fields,compose
        from .sheaf import contractions
        mx=o.xp
        kernels=contractions(o,s,cfg)
        def fields(u):
            return cross_fields(u,s)
        def factor(*parts):
            return decompose_fields(o,parts,s,cfg,kernels[0])[:5]
        args=fields(summary)
        mx.eval(args)
        elements=decompose_fields(o,args,s,cfg,kernels[0])
        same=elements[-1]
        mx.eval(elements)
        def contraction(*parts):
            y=compose(o,s,kernels,4,(*parts,same))
            return o.cat((0.5*(y[:,:a]+y[:,a:2*a]),y[:,2*a:]),1)
        _,partial=mx.vjp(contraction,list(elements[:-1]),[cot])
        mx.eval(partial)
        del elements,_
        _,seed=mx.vjp(factor,list(args),list(partial))
        mx.eval(seed)
        del partial,_,args
        return mx.vjp(fields,[summary],list(seed))[1][0]
    return interface(o,evaluate,summary,junction if o.device=="metal" and s.layout.local else None)



def embeddings(o, b, s, w, cfg):
    from .trunk import project, rms
    from .model import channels

    def nodes(sl, feats, params):
        node = o.xp.tanh(project(o,full_panel(o,feats),params["node"]))
        node = rms(o, node + o.xp.tanh(project(o, node, params["residual"])))
        ends = project(o, node, params["ends"])
        return node[:len(feats)], ends[:len(feats), :64], ends[:len(feats), 64:]

    node, left, right = sweep(o, nodes, (b["node"],), selection(w,"node","residual","ends"), cfg.tile_rows)
    tape = getattr(o, "row_tape", None)
    if tape is None:
        other = channels(o, s, right)
    else:
        # Keep the endpoint vectors. Regenerate the gather inside the small local derivative.
        other = right
    def initialize(sl, x, y, params):
        ids = b["col"][sl]
        modes = b["modes"]
        if o.device == "metal":
            from .metal_v2 import sample
            pair = sample(modes, ids, sl.start)
        else:
            pair = (modes[sl].swapaxes(1,2)[:,None] @ modes[ids]).reshape(len(x), len(ids[0]), 16)
        data = o.cat((b["edge"][sl], pair))
        q = paired_linear(o,data,params["input"])
        z = q + x[:,None] + o.cat((y[:,:8,:32],y[:,8:,32:]))
        return (mask_pairs(o,o.xp.tanh(z),b["valid"][sl]),)
    if tape is None:
        (h,) = sweep(o, initialize, (left, other), selection(w,"input"), cfg.tile_rows)
    else:
        mx = o.xp
        weight = w["input"]
        cuts = tuple(rows(len(left),cfg.tile_rows))
        parts = []
        for sl in cuts:
            (v,) = initialize(sl,left[sl],right[b["col"][sl]],{"input":weight})
            mx.async_eval(v)
            if parts:
                mx.eval(parts[-1])
            parts.append(v)
        h = o.cat(parts,0)
        mx.eval(h)
        def backward(cot):
            grads = []
            dw = None
            correction=()
            for sl in cuts:
                def apply(u,r,v):
                    return initialize(sl,u,r,{"input":v})
                _,(dl,dr,wi) = mx.vjp(apply,[left[sl],right[b["col"][sl]],weight],[cot[0][sl]])
                dw,correction=tile_sum(dw,(wi,),correction,len(cuts)>16)
                mx.async_eval(dl,dr,dw,*correction)
                if grads:
                    mx.eval(grads[-1])
                grads.append((dl,dr))
            a,bars = [o.cat(items,0) for items in zip(*grads,strict=True)]
            _,(v,) = mx.vjp(lambda u:channels(o,s,u),[right],[bars])
            return a,v,dw[0]
        tape.append((left,right,weight),(h,),backward)
    return h, node


def bank_reduce(o, x, w):
    """Use one dot product per bank, independent of the number of row blocks."""
    n = len(x)
    if n == 1:
        return bank_reduce(o, o.cat((x,x),0), w)[:1]
    r = len(w) // 64
    def apply(u, v):
        z = u.reshape(n,r,64).swapaxes(0,1) @ v.reshape(r,64,64)
        return z.swapaxes(0,1).sum(1)
    if o.is_torch:
        return apply(x,w)
    kernel = o.xp.custom_function(apply)
    @kernel.vjp
    def backward(primals, g, _):
        u,v = primals
        from omega.projection import block_product
        return g @ v.T, block_product(o,u,g)
    return kernel(x,w)


def leaf_bank(o, pool, w, t, cfg):
    """Apply the shared bank to the leaf mean and preserve the centered detail field."""
    from .trunk import rms, modulate
    n = len(pool)
    z = rms(o, pool)
    if n % 64:
        z = o.cat((z, o.zeros((64 - n % 64,64))), 0)
    z = z.reshape(-1,64,64)
    count = o.clip(n - o.ids(len(z)) * 64, 1, 64)
    mean = z.sum(1) / o.float(count)[:,None]
    if o.device=="metal":
        coarse = modulate(o, mean, w, t, cfg, packed=True)
    else:
        # Keep the CPU matrix kernel shape invariant under a change in leaf count.
        coarse = o.cat([modulate(o,mean[i:i+1],w,t,cfg,packed=True) for i in range(len(mean))],0)
    return (coarse[:,None] + .25 * (z-mean[:,None])).reshape(-1,64)[:n]


def packed_signal(o,x,live,params,t,cfg):
    """Evaluate the row profile through the actual triangle input."""
    from .trunk import project,rms
    valid = live[:,:8] | live[:,8:]
    bank = leaf_bank(o, row_mean(o, x, valid), params, t, cfg)
    if o.device == "metal":
        from .metal_v2 import normalize
        z = normalize(x, bank, valid)
    else:
        z = rms(o, x)
        z = (z + .38 * bank[:, None] + .12 * bank[:, None] * z) * o.float(valid)[...,None]
    q = project(o, full_panel(o,z), params[f"attend{t}"])
    attended, ab = canonical_attention(o,q,full_panel(o,live))
    return z,attended[:len(z)],ab[:len(z)]


def packed_stage(o, h, b, s, w, t, cfg):
    from .trunk import project, rms
    from .sheaf import attention
    if cfg.tile_rows % cfg.leaf:
        raise ValueError("A tile boundary must preserve whole leaves")
    n = len(h)
    if t:
        flip = lambda u: canonical_transpose(o,u,s)
        h = interface(o, flip, h, flip)
    exps = grid(o, h, cfg)
    name = f"context{t}"
    def profile(sl, x, params):
        live = b["valid"][sl]
        z,attended,ab = packed_signal(o,x,live,params,t,cfg)
        base = (project(o,full_panel(o,z),params[f"mix{t}"])
                + project(o,full_panel(o,attended),params[name][16:]))
        return base[:len(x)], ab
    weights = selection(w, *(f"{key}{t}" for key in ("gate", "expand", "reduce", "attend", "mix", "context")))
    base, ab = sweep(o, profile, (h,), weights, cfg.tile_rows)
    triangle = product(o, b, s, ab, cfg)
    del ab
    keys = tuple(f"{key}{j}" for j in range(t*cfg.depth//2,(t+1)*cfg.depth//2)
                 for key in ("a","b","w","c"))
    def transport(sl, x, u, v, params):
        live = b["valid"][sl]
        mask = o.float(live[:,:8] | live[:,8:])[...,None]
        scaled = o.xp.tanh(o.cat((v[:,:8],v[:,8:])) * (n ** (-cfg.folded_power)))
        expanded = o.cat((scaled,scaled*scaled))
        field = project(o,full_panel(o,expanded),params[name][:16])
        drive = o.xp.tanh(u + field[:len(x)]) * mask
        step = tuple(params[key] for key in keys)
        v = reversible(o,full_panel(o,x),full_panel(o,drive),step,cfg,exps)[:len(x)]
        if not t:
            v = v + paired_linear(o,b["inject"][sl],params["inject"])
        return (mask_pairs(o,v,live),)
    extra = () if t else ("inject",)
    (result,) = sweep(o, transport, (h,base,triangle), selection(w, name,*keys,*extra), cfg.tile_rows)
    return interface(o, flip, result, flip) if t else result


def packed_trunk(o, w, b, s, cfg):
    from .trunk import project, rms
    h, node = embeddings(o,b,s,w,cfg)
    for t in range(2):
        h = packed_stage(o,h,b,s,w,t,cfg)
    def heads(sl, x, h, params):
        valid = b["valid"][sl]
        summary = row_mean(o, h, valid[:,:8] | valid[:,8:])
        q = (project(o,full_panel(o,x),params["shape_in"][:96])
             + project(o,full_panel(o,summary),params["shape_in"][96:]))
        state = o.xp.tanh(q)
        site = project(o, state + o.xp.tanh(project(o, state, params["shape_mid"])), params["shape_out"])
        y = project(o,full_panel(o,rms(o,h)),params["metric_in"])
        y = o.xp.tanh(y)
        raw = o.cat((project(o,y[...,:32],params["metric_out"][:32]),
                     project(o,y[...,32:],params["metric_out"][32:])),1) * 1.41421356
        return site[:len(h)], raw[:len(h)] * o.float(valid)[...,None]
    weights = selection(w, "shape_in","shape_mid","shape_out","metric_in","metric_out")
    site, raw = sweep(o, heads, (node,h), weights, cfg.tile_rows)
    symmetric = lambda x: .5 * (x + transpose_packed(o, x, s, False))
    return s, site, interface(o, symmetric, raw, symmetric)



def pack_slots(o,x):
    """Place two groups of eight 32-channel slot fields in canonical coordinates."""
    return o.cat((x[:,:8],x[:,8:]))


def separate(o,x):
    return o.cat((x[...,:32],x[...,32:]),1)


def paired_linear(o,x,w):
    from .trunk import project
    a = full_panel(o,x)
    return o.cat((project(o,a[:,:8],w[:,:32]),project(o,a[:,8:],w[:,32:])))[:len(x)]


def canonical_transpose(o,h,s):
    if o.device=="metal":
        from .metal_v2 import canonical_flip
        return canonical_flip(h,s)
    return pack_slots(o,transpose_packed(o,separate(o,h),s))


def canonical_attention(o,q,valid):
    if o.device=="metal":
        from .metal_v2 import canonical_attention as apply
        return apply(q,valid)
    n=len(q)
    z=q[...,32:].reshape(n,8,3,4,16)
    a,k,v=(z[:,:,j].swapaxes(1,2) for j in range(3))
    mask=o.stack([valid[:,:8],valid[:,:8],valid[:,8:],valid[:,8:]],1)
    weights=o.softmax((a@k.swapaxes(2,3))*.25+o.xp.where(mask[:,:,None],0.,-1.e6),-1)
    out=(weights@v)*o.float(mask)[...,None]
    return out.swapaxes(1,2).reshape(n,8,64),o.xp.tanh(o.cat((q[...,:16],q[...,16:32]),1))


def mask_pairs(o,y,valid):
    return o.cat((y[...,:32]*o.float(valid[:,:8])[...,None],
                  y[...,32:]*o.float(valid[:,8:])[...,None]))
