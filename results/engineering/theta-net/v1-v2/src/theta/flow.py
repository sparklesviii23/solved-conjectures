# (c) 2026 Vlad-Andrei Pomirleanu
"""Conditional Hamiltonian shears on an integer grid. Vlad-Andrei Pomirleanu."""

from omega.dyadic import decode, encode, pack
from omega.ops import chunks
from omega.pairs import _vjp1
from omega.dyadic import reduce_sum
from omega.projection import project


def full_panel(o,x):
    """Keep the CPU matrix and batched attention paths for a short final leaf."""
    if o.device!="cpu" or len(x)%64==0:
        return x
    return o.cat((x,o.zeros(((-len(x))%64,*x.shape[1:]),x.dtype)),0)


def bias(o, v, b):
    """Broadcast adjoint with local row reductions and a common-grid outer sum."""

    def repeat(x):
        return o.xp.broadcast_to(x, v.shape)

    def adjoint(g):
        return reduce_sum(o, g.sum(1), axis=0, bits=30)

    return v + _vjp1(o, b, repeat, adjoint)


def force(o, q, drive, a, b):
    # At fixed drive this is the gradient of a separable log-cosh potential.
    return 0.45 * o.xp.tanh(bias(o, 0.5 * q + project(o, drive, a), b))


def tile(o, p, cfg):
    if p.ndim == 3:
        return min(cfg.chunk, max(1, 4096 // p.shape[1]))
    return cfg.chunk


def drift(o, p, w, c, cfg):
    # The tied transpose gives a symmetric Jacobian in momentum. This scalar
    # scale depends on the parameters only and bounds each displacement by one.
    bound = o.max(o.xp.abs(w).sum(-1))
    gain = 1 / o.clip(bound, 8.0 * cfg.expansion, 1e30)

    def step(v):
        u = full_panel(o,v) if v.ndim==3 and v.shape[1]==8 else v
        z = -gain * project(o,o.xp.tanh(bias(o,project(o,u,w),c)),w.T)
        return z if len(u)==len(v) else z[:len(v)]

    if len(p) <= tile(o, p, cfg):
        return step(p)
    return o.cat([step(p[sl]) for sl in chunks(len(p), tile(o, p, cfg))], 0)


def layers(params):
    return [params[i : i + 4] for i in range(0, len(params), 4)]


def forward_int(o, z, drive, params, cfg, exponents=None):
    d, bits = cfg.width, cfg.bits
    if exponents is None:
        q, eq = pack(o, z[..., :d], bits)
        p, ep = pack(o, z[..., d:], bits)
    else:
        eq, ep = exponents
        q = encode(o, z[..., :d], eq, bits)
        p = encode(o, z[..., d:], ep, bits)
    for a, b, w, c in layers(params):
        p = p + encode(o, force(o, decode(o, q, eq, bits), drive, a, b), ep, bits)
        q = q + encode(o, drift(o, decode(o, p, ep, bits), w, c, cfg), eq, bits)
    return q, p, eq, ep


def inverse_int(o, state, drive, params, cfg):
    q, p, eq, ep = state
    bits = cfg.bits
    for a, b, w, c in reversed(layers(params)):
        q = q - encode(o, drift(o, decode(o, p, ep, bits), w, c, cfg), eq, bits)
        p = p - encode(o, force(o, decode(o, q, eq, bits), drive, a, b), ep, bits)
    return q, p, eq, ep


def output(o, state, cfg):
    q, p, eq, ep = state
    return o.cat((decode(o, q, eq, cfg.bits), decode(o, p, ep, cfg.bits)))


def _vjp(o, fn, inputs, seed):
    if o.is_torch:
        with o.xp.enable_grad():
            vs = [v.detach().requires_grad_(True) for v in inputs]
            value = fn(*vs)
            grads = o.xp.autograd.grad(value, vs, seed)
        return value.detach(), grads
    values, grads = o.xp.vjp(fn, list(inputs), [seed])
    return values[0], grads


def drift_adjoint(o, p, w, c, g, cfg):
    outputs = []
    gradients = []
    gw = gc = None
    for sl in chunks(len(p), tile(o, p, cfg)):
        y, (gp, dw, dc) = _vjp(
            o, lambda pp, ww, cc: drift(o, pp, ww, cc, cfg), (p[sl], w, c), g[sl]
        )
        outputs.append(y)
        gradients.append(gp)
        gw = dw if gw is None else gw + dw
        gc = dc if gc is None else gc + dc
    return o.cat(outputs, 0), (o.cat(gradients, 0), gw, gc)


def backward(o, state, drive, params, dz, cfg):
    """Reconstruct one shear at a time. Only one local derivative graph is live."""
    q, p, eq, ep = state
    bits = cfg.bits
    dq, dp = dz[..., : cfg.width], dz[..., cfg.width :]
    dd = drive * 0
    grads = []
    for a, b, w, c in reversed(layers(params)):
        y, (gp, gw, gc) = drift_adjoint(o, decode(o, p, ep, bits), w, c, dq, cfg)
        q = q - encode(o, y, eq, bits)
        dp = dp + gp
        u, (gq, gd, ga, gb) = _vjp(
            o,
            lambda qq, dd, aa, bb: force(o, qq, dd, aa, bb),
            (decode(o, q, eq, bits), drive, a, b),
            dp,
        )
        p = p - encode(o, u, ep, bits)
        dq = dq + gq
        dd = dd + gd
        grads[0:0] = [ga, gb, gw, gc]
    return (o.cat((dq, dp)), dd, *grads)


def taped(o, z, drive, params, cfg):
    """Full-tape straight-through control with the same integer forward states."""
    bits = cfg.bits
    a, b = z[..., : cfg.width], z[..., cfg.width :]
    q, eq = pack(o, a, bits)
    p, ep = pack(o, b, bits)

    def ste(rounded, raw):
        return rounded + (raw - o.stop(raw))

    qf = ste(decode(o, q, eq, bits), a)
    pf = ste(decode(o, p, ep, bits), b)
    for u, v, w, c in layers(params):
        f = force(o, qf, drive, u, v)
        p = p + encode(o, f, ep, bits)
        pf = ste(decode(o, p, ep, bits), pf + f)
        g = drift(o, pf, w, c, cfg)
        q = q + encode(o, g, eq, bits)
        qf = ste(decode(o, q, eq, bits), qf + g)
    return o.cat((qf, pf))


def reversible(o, z, drive, params, cfg):
    """Constant retained state in depth at fixed drive and fixed grid exponents."""
    if not cfg.reversible:
        return taped(o, z, drive, params, cfg)
    if o.is_torch:

        class Reversible(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, x, d, *weights):
                state = forward_int(o, x, d, weights, cfg)
                ctx.save_for_backward(*state, d, *weights)
                return output(o, state, cfg)

            @staticmethod
            def backward(ctx, grad):
                tensors = ctx.saved_tensors
                return backward(o, tensors[:4], tensors[4], tensors[5:], grad, cfg)

        return Reversible.apply(z, drive, *params)

    @o.xp.custom_function
    def run(x, d, *weights):
        state = forward_int(o, x, d, weights, cfg)
        return output(o, state, cfg), *state

    @run.vjp
    def reverse(primals, cotangents, outputs):
        return backward(o, outputs[1:], primals[1], primals[2:], cotangents[0], cfg)

    return run(z, drive, *params)[0]
