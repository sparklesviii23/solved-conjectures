# (c) 2026 Vlad-Andrei Pomirleanu
"""Shared-exponent signed states and repeatable gather adjoints.

The fixed grid is lossy at its input. Its integer updates are lossless.
A separate full-range superaccumulator supplies a numerical control.
"""

from math import prod


def _parts(o, x):
    if x.dtype != o.fp:
        raise TypeError("Only binary32 inputs are supported")
    raw = o.view(o.stop(x), o.i32)
    exp = (raw >> 23) & 255
    mant = (raw & 0x7FFFFF) | (o.cast(exp > 0, o.i32) << 23)
    return raw < 0, exp, mant


def exponent(o, x):
    """floor(log2(max(abs(x)))) + 1, with exponent zero for an all-zero block."""
    raw = o.max(o.view(o.stop(x), o.i32) & 0x7FFFFFFF)
    biased = raw >> 23
    # In a subnormal, count the significant fraction bits by integer search.
    m = raw & 0x7FFFFF
    top = m * 0
    for shift in (16, 8, 4, 2, 1):
        above = m >= (1 << shift)
        top = top + o.cast(above, o.i32) * shift
        m = o.xp.where(above, m >> shift, m)
    sub = o.xp.where(raw == 0, 0, top - 148)
    return o.xp.where(biased == 0, sub, biased - 126)


def encode(o, x, e, bits=30):
    """Truncate toward zero on a shared grid. Require |x| < 2**e."""
    if not 1 <= bits <= 30:
        raise ValueError("Invalid precision")
    if x.dtype != o.fp:
        raise TypeError("Only binary32 inputs are supported")
    if o.device == "cuda":
        from .cuda_grid import encode as pack_cuda

        return pack_cuda(x, e, bits)
    if o.device == "metal":
        from .metal_grid import encode as pack_metal

        return pack_metal(x, e, bits)
    negative, biased, mant = _parts(o, x)
    shift = o.clip(biased, 1, 255) - 150 + bits - e
    # The least subnormal has only one significant bit. Its exponent can
    # require all 29 left shifts. The block bound keeps the result below 2**30.
    mag = (mant << o.clip(shift, 0, 29)) >> o.clip(-shift, 0, 30)
    return o.cast(o.xp.where(negative, -mag, mag), o.i64)


def decode(o, state, e, bits=30):
    """Round a bounded signed integer times 2**(e-bits) to binary32."""
    if not 1 <= bits <= 30:
        raise ValueError("Invalid precision")
    if o.device == "cuda":
        from .cuda_grid import decode as unpack_cuda

        return unpack_cuda(state, e, bits)
    if o.device == "metal":
        from .metal_grid import decode as unpack_metal

        return unpack_metal(state, e, bits)
    exp = e - bits
    raw = o.view(o.float(state), o.i32)
    biased = ((raw >> 23) & 255) + exp
    normal = (o.clip(biased, 1, 254) << 23) | (raw & 0x7FFFFF)
    # Work in units of the least subnormal. Round from the integer source,
    # including a possible carry into the smallest normal number.
    drop = o.clip(-149 - exp, 0, 29)
    scale = (drop * 0 + 1) << drop
    mag = o.xp.where(state < 0, -state, state)
    rem = o.cast(mag, o.i32) & (scale - 1)
    top = o.cast(mag >> o.cast(drop, o.i64), o.i32)
    up = (2 * rem > scale) | ((2 * rem == scale) & ((top & 1) != 0))
    sub = (top + o.cast(up, o.i32)) << o.clip(149 + exp, 0, 23)
    payload = o.xp.where(biased <= 0, sub, normal)
    payload = o.xp.where(biased >= 255, 0x7F800000, payload)
    payload = o.xp.where(state == 0, 0, payload)
    return o.view(payload | (raw & -2147483648), o.fp)


def pack(o, x, bits):
    # All increments use a bounded tanh. This fixed exponent also covers them.
    e = o.clip(exponent(o, x), 1, 128)
    return encode(o, x, e, bits), e


def reduce_sum(o, x, axis=0, bits=30):
    if not 1 <= bits <= 30:
        raise ValueError("Invalid precision")
    if x.shape[axis] >= 1 << (63 - bits):
        raise OverflowError("Block sum exceeds the signed accumulator bound")
    e = exponent(o, x)
    if axis == 1 and x.shape[1] <= 64 and o.device in ("metal", "cuda"):
        if o.device == "cuda":
            from .cuda_grid import star
        else:
            from .metal_grid import star
        s = star(x, e, bits)
    else:
        s = encode(o, x, e, bits).sum(axis)
    return decode(o, s, e, bits)


def exact_sum(o, x, axis=0):
    """Sum finite binary32 values with base-2^16 signed integer bins.

    Each term contributes to at most three bins. The final rounding to
    nearest, ties to even, uses integer guard and sticky bits.
    """
    if x.shape[axis] >= (1 << 30):
        raise OverflowError("Too many inputs")
    negative, biased, mant = _parts(o, x)
    shift = o.clip(biased, 1, 255) - 1
    base = shift >> 4
    word = o.cast(mant, o.i64) << o.cast(shift & 15, o.i64)
    signed = o.xp.where(negative, -word, word)
    limbs = []
    # Split the magnitude before restoring the sign to bound each bin.
    for i in range(20):
        part = (word >> o.cast(16 * o.clip(i - base, 0, 2), o.i64)) & 65535
        part = o.xp.where((i >= base) & (i < base + 3), part, 0)
        limbs.append(o.xp.where(signed < 0, -part, part).sum(axis))
    carry = limbs[0] * 0
    for val in limbs:
        carry = (carry + val) >> 16
    neg = carry < 0
    digits = []
    carry = carry * 0
    for val in limbs:
        total = carry + o.xp.where(neg, -val, val)
        digits.append(total & 65535)
        carry = total >> 16
    top = digits[0] * 0 - 1
    for i, val in enumerate(digits):
        b = val * 0 + 16 * i
        v = val
        for s in (8, 4, 2, 1):
            big = v >= (1 << s)
            b = b + o.cast(big, o.i64) * s
            v = o.xp.where(big, v >> s, v)
        top = o.xp.where(val > 0, b, top)
    drop = o.clip(top - 23, 0, 320)
    kept = top * 0
    guard = top * 0
    sticky = top * 0
    for i, v in enumerate(digits):
        r = drop - 16 * i
        part = (v >> o.clip(r, 0, 16)) << o.clip(-r, 0, 24)
        kept = kept | part
        g = (v >> o.clip(r - 1, 0, 16)) & 1
        guard = guard | o.xp.where((r >= 1) & (r <= 16), g, 0)
        sticky = sticky | (v & (((v * 0 + 1) << o.clip(r - 1, 0, 16)) - 1))
    up = guard & ((kept & 1) | o.cast(sticky != 0, o.i64))
    raw = (drop << 23) + kept + up
    raw = o.clip(raw, 0, 0x7F800000) | (o.cast(neg, o.i64) << 31)
    return o.view(o.cast(raw, o.i32), o.fp)


def _ends(o, keys, n):
    sites = o.ids(n)
    if o.is_torch:
        return o.xp.searchsorted(keys, sites, right=True)
    lo = sites * 0
    hi = lo + keys.shape[0]
    for _ in range(keys.shape[0].bit_length()):
        mid = (lo + hi) >> 1
        move = keys[o.clip(mid, 0, keys.shape[0] - 1)] <= sites
        lo = o.xp.where((lo < hi) & move, mid + 1, lo)
        hi = o.xp.where(move, hi, mid)
    return lo


def segment_sum(o, x, index, n, bits=30):
    """Deterministic many-to-one adjoint via sorted integer prefix differences."""
    if not 1 <= bits <= 30:
        raise ValueError("Invalid precision")
    count = prod(index.shape)
    out = (n,) + tuple(x.shape[index.ndim :])
    if count == 0:
        return o.zeros(out)
    if count >= 1 << (63 - bits):
        raise OverflowError("Segment prefix exceeds the signed accumulator bound")
    if o.device == "cuda" and count <= 8192 and n <= 80 and n * x.numel() <= 1048576:
        from .cuda_grid import short_segment

        return short_segment(x, index, exponent(o, x), n, bits)
    keys = index.reshape(-1)
    order = o.sortidx(keys)
    ends = _ends(o, keys[order], n)
    e = exponent(o, x)
    values = encode(o, x.reshape(count, -1), e, bits)[order]
    if o.is_torch:
        prefix = o.xp.cumsum(values, dim=0, dtype=o.i64)
    else:
        prefix = o.xp.cumsum(values, axis=0)
    zero = o.zeros((1, values.shape[1]), o.i64)
    last = o.cat((zero, prefix), 0)[ends]
    totals = last - o.cat((zero, last[:-1]), 0)
    return decode(o, totals.reshape(out), e, bits)


def gather(o, x, index, deterministic=True):
    """Gather with a quantized adjoint for repeated indices."""
    if not deterministic:
        return x[index]
    n = x.shape[0]
    if o.is_torch:
        if not x.requires_grad or not o.xp.is_grad_enabled():
            return x[index]

        class Take(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, z):
                return z[index]

            @staticmethod
            def backward(ctx, grad):
                return segment_sum(o, grad, index, n)

        return Take.apply(x)

    @o.xp.custom_function
    def take(z):
        return z[index]

    @take.vjp
    def adjoint(primals, grad, result):
        return segment_sum(o, grad, index, n)

    return take(x)
