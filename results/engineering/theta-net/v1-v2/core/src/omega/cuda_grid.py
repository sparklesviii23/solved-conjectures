# (c) 2026 Vlad-Andrei Pomirleanu
"""Fused grid conversion and reverse-star accumulation. Vlad-Andrei Pomirleanu."""

import torch
import triton
import triton.language as tl


@triton.jit
def _grid(x, exponent, bits: tl.constexpr):
    raw = x.to(tl.int32, bitcast=True)
    exp = (raw >> 23) & 255
    mant = (raw & 8388607) | ((exp > 0).to(tl.int32) << 23)
    shift = tl.maximum(exp, 1) - 150 + bits - exponent
    left = tl.minimum(29, tl.maximum(0, shift))
    right = tl.minimum(30, tl.maximum(0, -shift))
    mag = (mant << left) >> right
    return tl.where(raw < 0, -mag, mag).to(tl.int64)


@triton.jit
def _pack(X, E, Y, n, BITS: tl.constexpr, BLOCK: tl.constexpr):
    i = tl.program_id(0) * BLOCK + tl.arange(0, BLOCK)
    x = tl.load(X + i, mask=i < n, other=0.0)
    val = _grid(x, tl.load(E), BITS)
    tl.store(Y + i, val, mask=i < n)


@triton.jit
def _sum_star(X, E, Y, count, width, K: tl.constexpr, STEP: tl.constexpr, BITS: tl.constexpr):
    site = tl.program_id(0)
    v = tl.program_id(1) * STEP + tl.arange(0, STEP)
    j = tl.arange(0, K)
    pos = site * width * count + j[:, None] * width + v[None, :]
    x = tl.load(X + pos, mask=(j[:, None] < count) & (v[None, :] < width), other=0.0)
    code = _grid(x, tl.load(E), BITS)
    total = tl.sum(code, axis=0, dtype=tl.int64)
    tl.store(Y + site * width + v, total, mask=v < width)


def encode(x, e, bits):
    x = x.contiguous()
    out = torch.empty_like(x, dtype=torch.int64)
    _pack[(triton.cdiv(x.numel(), 256),)](x, e, out, x.numel(), bits, 256)
    return out


def star(x, e, bits):
    x = x.contiguous()
    n, k = x.shape[:2]
    width = x.numel() // (n * k)
    out = torch.empty((n, *x.shape[2:]), dtype=torch.int64, device=x.device)
    _sum_star[(n, triton.cdiv(width, 64))](x, e, out, k, width, triton.next_power_of_2(k), 64, bits)
    return out


@triton.jit
def _pcr(D, A, B, X, n, cols, LOG: tl.constexpr, SIZE: tl.constexpr):
    # One independent right hand side per program. All row exchanges
    # occur inside the same program, with no global atomic updates.
    row = tl.arange(0, SIZE)
    col = tl.program_id(0)
    d = tl.load(D + row, mask=row < n, other=1.0)
    a = tl.load(A + row - 1, mask=(row > 0) & (row < n), other=0.0)
    c = tl.load(A + row, mask=row + 1 < n, other=0.0)
    f = tl.load(B + row * cols + col, mask=row < n, other=0.0)
    for j in tl.static_range(LOG):
        left = tl.maximum(row - (1 << j), 0)
        right = tl.minimum(row + (1 << j), SIZE - 1)
        l = a / tl.gather(d, left, axis=0)
        r = c / tl.gather(d, right, axis=0)
        d = d - l * tl.gather(c, left, axis=0) - r * tl.gather(a, right, axis=0)
        f = f - l * tl.gather(f, left, axis=0) - r * tl.gather(f, right, axis=0)
        a = -l * tl.gather(a, left, axis=0)
        c = -r * tl.gather(c, right, axis=0)
    tl.store(X + row * cols + col, f / d, mask=row < n)


def _solve(diagonal, off, rhs):
    n, k = rhs.shape
    out = torch.empty((n, k), device=rhs.device, dtype=rhs.dtype)
    power = triton.next_power_of_2(n)
    _pcr[(k,)](
        diagonal.contiguous(),
        off.contiguous(),
        rhs.contiguous(),
        out,
        n,
        k,
        power.bit_length() - 1,
        power,
        num_warps=1 if power <= 128 else 4,
    )
    return out


class Tridiagonal(torch.autograd.Function):
    @staticmethod
    def forward(ctx, diagonal, off, rhs):
        solution = _solve(diagonal, off, rhs)
        ctx.save_for_backward(diagonal, off, solution)
        return solution

    @staticmethod
    def backward(ctx, grad):
        diagonal, off, x = ctx.saved_tensors
        g = _solve(diagonal, off, grad)
        d = -(g * x).sum(-1)
        a = -(g[1:] * x[:-1] + g[:-1] * x[1:]).sum(-1)
        return d, a, g


@triton.jit
def _restore(state, exp):
    raw = state.to(tl.float32).to(tl.int32, bitcast=True)
    biased = ((raw >> 23) & 255) + exp
    normal = (tl.minimum(254, tl.maximum(1, biased)) << 23) | (raw & 8388607)
    drop = tl.minimum(29, tl.maximum(0, -149 - exp))
    scale = 1 << drop
    mag = tl.where(state < 0, -state, state)
    rem = mag.to(tl.int32) & (scale - 1)
    top = (mag >> drop).to(tl.int32)
    up = (2 * rem > scale) | ((2 * rem == scale) & ((top & 1) != 0))
    sub = (top + up.to(tl.int32)) << tl.minimum(23, tl.maximum(0, 149 + exp))
    payload = tl.where(biased <= 0, sub, normal)
    payload = tl.where(biased >= 255, 2139095040, payload)
    payload = tl.where(state == 0, 0, payload)
    return (payload | (raw & -2147483648)).to(tl.int32).to(tl.float32, bitcast=True)


@triton.jit
def _unpack(X, E, Y, n, BITS: tl.constexpr, BLOCK: tl.constexpr):
    i = tl.program_id(0) * BLOCK + tl.arange(0, BLOCK)
    x = tl.load(X + i, mask=i < n, other=0)
    tl.store(Y + i, _restore(x, tl.load(E) - BITS), mask=i < n)


def decode(state, e, bits):
    x = state.contiguous()
    out = torch.empty_like(x, dtype=torch.float32)
    _unpack[(triton.cdiv(x.numel(), 256),)](x, e, out, x.numel(), bits, 256)
    return out


@triton.jit
def _short_segment(X, I, E, Y, count, width, K: tl.constexpr, W: tl.constexpr, BITS: tl.constexpr):
    # A target scans the same short edge list in one program. No atomics.
    site = tl.program_id(0)
    v = tl.program_id(1) * W + tl.arange(0, W)
    j = tl.arange(0, K)
    member = tl.load(I + j, mask=j < count, other=-1) == site
    take = member[:, None] & (v[None, :] < width)
    e = tl.load(E)
    x = tl.load(X + j[:, None] * width + v[None, :], mask=take, other=0.0)
    code = _grid(x, e, BITS)
    total = tl.sum(code, axis=0, dtype=tl.int64)
    tl.store(Y + site * width + v, _restore(total, e - BITS), mask=v < width)


def short_segment(x, index, e, n, bits):
    x = x.contiguous()
    count = index.numel()
    width = x.numel() // count
    out = torch.empty((n, *x.shape[index.ndim :]), dtype=x.dtype, device=x.device)
    length = triton.next_power_of_2(count)
    cols = max(1, min(16, 2048 // length, triton.next_power_of_2(width)))
    _short_segment[(n, triton.cdiv(width, cols))](
        x, index.contiguous(), e, out, count, width, length, cols, bits
    )
    return out


@triton.jit
def _cross_rows(A, B, NB, TRI, Y, k, c, K: tl.constexpr, C: tl.constexpr):
    # Evaluate one stored edge per program. The common-neighbor table uses
    # the row width as its sentinel. No four-dimensional gather is written.
    edge = tl.program_id(0)
    i = edge // k
    j = tl.load(NB + edge)
    u = tl.arange(0, K)
    d = tl.arange(0, C)
    v = tl.load(TRI + edge * k + u, mask=u < k, other=k).to(tl.int32)
    active = (v[:, None] < k) & (d[None, :] < c)
    a = tl.load(A + (i * k + u[:, None]) * c + d[None, :], mask=active, other=0.0)
    b = tl.load(B + (j * k + v[:, None]) * c + d[None, :], mask=active, other=0.0)
    total = tl.sum(a * b, axis=0)
    tl.store(Y + edge * c + d, total, mask=d < c)


def cross_rows(a, b, nbr, tri):
    n, k, c = a.shape
    out = torch.empty((n, k, c), device=a.device, dtype=a.dtype)
    _cross_rows[(n * k,)](
        a.contiguous(),
        b.contiguous(),
        nbr.contiguous(),
        tri.contiguous(),
        out,
        k,
        c,
        triton.next_power_of_2(k),
        triton.next_power_of_2(c),
        num_warps=2,
        enable_fp_fusion=False,
    )
    return out


@triton.jit
def _jacobi4(A, Y):
    # A single block rotates two disjoint index pairs per substep.
    r = tl.arange(0, 16)
    i = r // 4
    j = r % 4
    a = tl.load(A + r)
    v = (i == j).to(tl.float32)
    for _ in range(6):
        for p in tl.static_range(1, 4):
            partner = j ^ p
            x = tl.gather(a, j * 5, axis=0)
            off = tl.gather(a, j * 4 + partner, axis=0)
            delta = tl.gather(a, partner * 5, axis=0) - x
            sign = tl.where((delta > 0) | ((delta == 0) & (partner > j)), 1.0, -1.0)
            tangent = (
                2.0
                * off
                * sign
                / (tl.abs(delta) + tl.sqrt(delta * delta + 4.0 * off * off + 1.0e-30))
            )
            cosine = tl.rsqrt(1.0 + tangent * tangent)
            sine = tl.gather(cosine * tangent, partner, axis=0)
            u = tl.gather(cosine, i, axis=0) * a + tl.gather(sine, i, axis=0) * tl.gather(
                a, r ^ (4 * p), axis=0
            )
            a = u * cosine + tl.gather(u, r ^ p, axis=0) * sine
            a = 0.5 * (a + tl.gather(a, j * 4 + i, axis=0))
            v = v * cosine + tl.gather(v, r ^ p, axis=0) * sine
    pos = tl.argmax(tl.where(i == j, a, -float("inf")), axis=0)
    tl.store(Y + i, v, mask=j == (pos // 5))


def principal_quaternion(k):
    out = torch.empty((4,), device=k.device, dtype=k.dtype)
    _jacobi4[(1,)](k.contiguous(), out, num_warps=1, enable_fp_fusion=False)
    return out
