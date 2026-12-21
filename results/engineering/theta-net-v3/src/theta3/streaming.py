# (c) 2026 Vlad-Andrei Pomirleanu
"""Integer shear transport with a terminal-state reverse pass and bounded row sweeps."""

from omega.dyadic import exponent, encode as to_words, decode as to_float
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
    if value.dtype != o.i32 or step.dtype != o.i32:
        raise ValueError("A signed word needs 32 bits")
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



def encode(o, x, e, bits):
    if bits != 24:
        raise ValueError("Fixed 24 places")
    return o.cast(to_words(o, x, e, bits),o.i32)


def decode(o, state, e, bits):
    return to_float(o,o.cast(state,o.i64),e,bits)
