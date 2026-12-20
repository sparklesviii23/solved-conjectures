# (c) 2026 Vlad-Andrei Pomirleanu
"""Bounded incidence and grid contraction kernels."""

import torch
import triton
import triton.language as tl
from omega.cuda_grid import _grid, _restore


@triton.jit
def _incidence(ID, Valid, Rev, Slots, K: tl.constexpr, P: tl.constexpr):
    e = tl.program_id(0)
    i = e // K
    j = tl.load(ID + e).to(tl.int32)
    live = tl.load(Valid + e)
    a = tl.arange(0, P)
    u = tl.load(ID + i * K + a, mask=a < K, other=0)
    v = tl.load(ID + j * K + a, mask=a < K, other=0)
    va = tl.load(Valid + i * K + a, mask=a < K, other=0)
    vb = tl.load(Valid + j * K + a, mask=a < K, other=0)
    reverse = tl.min(tl.where((v == i) & vb, a, K), axis=0)
    tl.store(Rev + e, tl.where(live, j * K + reverse, e))
    hit = (u[:, None] == v[None, :]) & vb[None, :]
    pos = tl.min(tl.where(hit, a[None, :], K), axis=1)
    tl.store(Slots + e * K + a, tl.where(va & live, pos, K), mask=a < K)


def incidence(idx, valid):
    n, k = idx.shape
    rev = torch.empty_like(idx, memory_format=torch.contiguous_format)
    tri = torch.empty((n, k, k), device=idx.device, dtype=torch.uint8)
    _incidence[(n * k,)](
        idx.contiguous(), valid.contiguous(), rev, tri, k, triton.next_power_of_2(k), num_warps=1
    )
    return rev, tri


@triton.jit
def _intersection(
    A, B, Idx, T, Z, K: tl.constexpr, C: tl.constexpr, P: tl.constexpr, W: tl.constexpr
):
    e = tl.program_id(0)
    i = e // K
    j = tl.load(Idx + e).to(tl.int32)
    a = tl.arange(0, P)
    c = tl.arange(0, W)
    v = tl.load(T + e * K + a, mask=a < K, other=K).to(tl.int32)
    use = (v[:, None] < K) & (c[None, :] < C)
    x = tl.load(A + (i * K + a[:, None]) * C + c[None, :], mask=use, other=0.0)
    y = tl.load(B + (j * K + v[:, None]) * C + c[None, :], mask=use, other=0.0)
    z = x * y
    top = tl.max(z.to(tl.int32, bitcast=True) & 2147483647, axis=0)
    e0 = top >> 23
    frac = top & 8388607
    sub = frac * 0 - 148
    for bit in tl.static_range(5):
        d = 16 >> bit
        inc = frac >= (1 << d)
        sub += tl.where(inc, d, 0)
        frac = tl.where(inc, frac >> d, frac)
    power = tl.where(e0 == 0, tl.where(top == 0, 0, sub), e0 - 126)
    t = tl.sum(_grid(z, power[None, :], 30), axis=0, dtype=tl.int64)
    tl.store(Z + e * C + c, _restore(t, power - 30), mask=c < C)


def intersections(a, b, idx, tri):
    n, k, c = a.shape
    out = torch.empty_like(a, memory_format=torch.contiguous_format)
    _intersection[(n * k,)](
        a.contiguous(),
        b.contiguous(),
        idx.contiguous(),
        tri.contiguous(),
        out,
        k,
        c,
        triton.next_power_of_2(k),
        triton.next_power_of_2(c),
        num_warps=1,
        enable_fp_fusion=False,
    )
    return out


@triton.jit
def _sample_blocks(H, I, Y, K: tl.constexpr):
    e = tl.program_id(0)
    i = e // K
    j = tl.load(I + e).to(tl.int32)
    row = tl.arange(0, 64)
    channel = tl.arange(0, 4)
    offset = row[:, None] * 4 + channel[None, :]
    u = tl.load(H + i * 256 + offset)
    v = tl.load(H + j * 256 + offset)
    z = tl.sum(u[:, :, None] * v[:, None, :], axis=0)
    tl.store(Y + e * 16 + channel[:, None] * 4 + channel[None, :], z)


def sample_blocks(modes, index):
    n, k = index.shape
    out = modes.new_empty((n, k, 16))
    _sample_blocks[(n * k,)](
        modes.contiguous(), index.contiguous(), out, k, num_warps=1, enable_fp_fusion=False
    )
    return out


@triton.jit
def _write_rows(Z, ID, Active, V, L: tl.constexpr, K: tl.constexpr, B: tl.constexpr):
    row = tl.program_id(0)
    k = tl.arange(0, B)
    q = row * K + k
    ok = (k < K) & tl.load(Active + q, mask=k < K, other=0).to(tl.int1)
    j = tl.load(ID + q, mask=ok, other=0)
    tl.store(Z + row * L + j, tl.load(V + q, mask=ok, other=0.0), mask=ok)


def write_rows(base, j, active, value):
    """The live columns are distinct. Invalid columns cannot write."""
    z = base.contiguous().clone()
    n, k = j.shape
    _write_rows[(n,)](
        z,
        j.contiguous(),
        active.contiguous(),
        value.contiguous(),
        z.shape[1],
        k,
        triton.next_power_of_2(k),
        num_warps=1,
    )
    return z


class Insertion(torch.autograd.Function):
    @staticmethod
    def forward(ctx, base, j, mask, value):
        ctx.save_for_backward(j, mask)
        return write_rows(base, j, mask, value)

    @staticmethod
    def backward(ctx, grad):
        j, mask = ctx.saved_tensors
        g = grad.gather(1, j) * mask
        base = write_rows(grad, j, mask, torch.zeros_like(g)) if ctx.needs_input_grad[0] else None
        return base, None, None, g


class Selection(torch.autograd.Function):
    @staticmethod
    def forward(ctx, a, j, mask):
        ctx.save_for_backward(j, mask)
        ctx.size = a.shape
        return a.gather(1, j) * mask

    @staticmethod
    def backward(ctx, grad):
        j, mask = ctx.saved_tensors
        return write_rows(grad.new_zeros(ctx.size), j, mask, grad), None, None


@triton.jit
def _powers(Raw, Exp, COUNT: tl.constexpr):
    t = tl.arange(0, COUNT)
    raw = tl.load(Raw + t)
    m = raw & 8388607
    top = raw * 0
    for bit in tl.static_range(5):
        d = 16 >> bit
        inc = m >= (1 << d)
        top = top + tl.where(inc, d, 0)
        m = tl.where(inc, m >> d, m)
    e = raw >> 23
    tl.store(Exp + t, tl.where(raw == 0, 0, tl.where(e == 0, top - 148, e - 126)))


def exponents(h):
    x = h.detach().contiguous().view(torch.int32)
    raw = (x.reshape(-1, 2, h.shape[-1] // 2) & 0x7FFFFFFF).amax((0, 2))
    t = torch.empty_like(raw)
    _powers[(1,)](raw, t, 2, num_warps=1)
    return t.unbind()


def shear(o, h, drive, params, cfg):
    from omega.flow import forward_int, output, backward

    class S(torch.autograd.Function):
        @staticmethod
        def forward(ctx, z, d, *weights):
            state = forward_int(o, z, d, weights, cfg, exponents(z))
            ctx.save_for_backward(*state, d, *weights)
            return output(o, state, cfg)

        @staticmethod
        def backward(ctx, grad):
            args = ctx.saved_tensors
            return backward(o, args[:4], args[4], args[5:], grad, cfg)

    return S.apply(h, drive, *params)


@triton.jit
def _rms(X, G, Z, T, ADJ: tl.constexpr, W: tl.constexpr, B: tl.constexpr):
    row = tl.program_id(0) * B + tl.arange(0, B)
    ix = row[:, None] * W + tl.arange(0, W)[None, :]
    active = row[:, None] < T
    x = tl.load(X + ix, mask=active, other=0.0)
    h = tl.rsqrt(tl.sum(x * x, axis=1) / W + 1.0e-5)
    y = x * h[:, None]
    if ADJ:
        g = tl.load(G + ix, mask=active, other=0.0)
        dot = tl.sum(g * y, axis=1) / W
        y = (g - dot[:, None] * y) * h[:, None]
    tl.store(Z + ix, y, mask=active)


def _normalize(x, g=None):
    x = x.contiguous()
    width = x.shape[-1]
    count = x.numel() // width
    z = torch.empty_like(x)
    block = max(1, 1024 // width)
    _rms[(triton.cdiv(count, block),)](
        x,
        x if g is None else g.contiguous(),
        z,
        count,
        g is not None,
        width,
        block,
        enable_fp_fusion=False,
    )
    return z


class Normalize(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        ctx.save_for_backward(x)
        return _normalize(x)

    @staticmethod
    def backward(ctx, g):
        return _normalize(ctx.saved_tensors[0], g)


@triton.jit
def _rotation(X, G, Z, N, ADJ: tl.constexpr, B: tl.constexpr):
    i = tl.program_id(0) * B + tl.arange(0, B)
    ok = i < N
    a = tl.load(X + 3 * i, mask=ok, other=0.0)
    b = tl.load(X + 3 * i + 1, mask=ok, other=0.0)
    c = tl.load(X + 3 * i + 2, mask=ok, other=0.0)
    q = a * a + b * b + c * c
    d = 1.0 + q
    h = 1.0 - q
    r00 = (h + 2.0 * a * a) / d
    r01 = (2.0 * a * b - 2.0 * c) / d
    r02 = (2.0 * a * c + 2.0 * b) / d
    r10 = (2.0 * a * b + 2.0 * c) / d
    r11 = (h + 2.0 * b * b) / d
    r12 = (2.0 * b * c - 2.0 * a) / d
    r20 = (2.0 * a * c - 2.0 * b) / d
    r21 = (2.0 * b * c + 2.0 * a) / d
    r22 = (h + 2.0 * c * c) / d
    if not ADJ:
        tl.store(Z + 9 * i, r00, mask=ok)
        tl.store(Z + 9 * i + 1, r01, mask=ok)
        tl.store(Z + 9 * i + 2, r02, mask=ok)
        tl.store(Z + 9 * i + 3, r10, mask=ok)
        tl.store(Z + 9 * i + 4, r11, mask=ok)
        tl.store(Z + 9 * i + 5, r12, mask=ok)
        tl.store(Z + 9 * i + 6, r20, mask=ok)
        tl.store(Z + 9 * i + 7, r21, mask=ok)
        tl.store(Z + 9 * i + 8, r22, mask=ok)
    else:
        p = G + 9 * i
        u = tl.load(p, mask=ok, other=0.0)
        v = tl.load(p + 1, mask=ok, other=0.0)
        w = tl.load(p + 2, mask=ok, other=0.0)
        x = tl.load(p + 3, mask=ok, other=0.0)
        y = tl.load(p + 4, mask=ok, other=0.0)
        z = tl.load(p + 5, mask=ok, other=0.0)
        l = tl.load(p + 6, mask=ok, other=0.0)
        m = tl.load(p + 7, mask=ok, other=0.0)
        n = tl.load(p + 8, mask=ok, other=0.0)
        r = u * r00 + v * r01 + w * r02 + x * r10 + y * r11 + z * r12 + l * r20 + m * r21 + n * r22
        k = u + y + n + r
        da = (2.0 * u - k) * a + (v + x) * b + (w + l) * c + (m - z)
        db = (x + v) * a + (2.0 * y - k) * b + (z + m) * c + (w - l)
        dc = (l + w) * a + (m + z) * b + (2.0 * n - k) * c + (x - v)
        tl.store(Z + 3 * i, 2.0 * da / d, mask=ok)
        tl.store(Z + 3 * i + 1, 2.0 * db / d, mask=ok)
        tl.store(Z + 3 * i + 2, 2.0 * dc / d, mask=ok)


class Rotation(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        x = x.contiguous()
        ctx.save_for_backward(x)
        z = x.new_empty((*x.shape, 3))
        _rotation[(triton.cdiv(x.numel() // 3, 256),)](
            x, x, z, x.numel() // 3, False, 256, enable_fp_fusion=False
        )
        return z

    @staticmethod
    def backward(ctx, g):
        x = ctx.saved_tensors[0]
        z = torch.empty_like(x)
        _rotation[(triton.cdiv(x.numel() // 3, 256),)](
            x, g.contiguous(), z, x.numel() // 3, True, 256, enable_fp_fusion=False
        )
        return z


@triton.jit
def _moments(X, G, NORM, M, V, EMA, CLOCK, N, B: tl.constexpr):
    idx = tl.program_id(0) * B + tl.arange(0, B)
    ok = idx < N
    lr = tl.load(CLOCK)
    rate = tl.load(CLOCK + 1)
    d1 = tl.load(CLOCK + 2)
    d2 = tl.load(CLOCK + 3)
    scale = tl.load(NORM) + 1.0e-6
    g = tl.load(G + idx, mask=ok, other=0.0) / tl.where(scale < 1.0, 1.0, scale)
    a = 0.9 * tl.load(M + idx, mask=ok, other=0.0) + 0.1 * g
    b = 0.999 * tl.load(V + idx, mask=ok, other=0.0) + 0.001 * g * g
    x = tl.load(X + idx, mask=ok, other=0.0)
    e = tl.load(EMA + idx, mask=ok, other=0.0)
    y = x - lr * ((a * d1) / (tl.sqrt(b * d2) + 1.0e-8))
    tl.store(X + idx, y, mask=ok)
    tl.store(M + idx, a, mask=ok)
    tl.store(V + idx, b, mask=ok)
    tl.store(EMA + idx, e + rate * (y - e), mask=ok)


def moments(x, g, m, v, ema, clock):
    norm = torch.linalg.vector_norm(g)
    _moments[(triton.cdiv(x.numel(), 256),)](
        x, g.contiguous(), norm, m, v, ema, clock, x.numel(), 256, enable_fp_fusion=False
    )
