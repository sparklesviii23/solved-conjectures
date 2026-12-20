# (c) 2026 Vlad-Andrei Pomirleanu
"""Fused star-volume gradient and its analytic adjoint. Vlad-Andrei Pomirleanu."""

import torch
import triton
import triton.language as tl
from triton.language.extra.cuda import libdevice


@triton.jit
def _edge(X, r, a, m):
    return (
        tl.load(X + 3 * a, mask=m, other=0.0) - tl.load(X + 3 * r, mask=m, other=0.0),
        tl.load(X + 3 * a + 1, mask=m, other=0.0) - tl.load(X + 3 * r + 1, mask=m, other=0.0),
        tl.load(X + 3 * a + 2, mask=m, other=0.0) - tl.load(X + 3 * r + 2, mask=m, other=0.0),
    )


@triton.jit
def _mul(a, f):
    return (a[0] * f, a[1] * f, a[2] * f)


@triton.jit
def _add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


@triton.jit
def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


@triton.jit
def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


@triton.jit
def _write(Y, r, v, m):
    tl.store(Y + 9 * r, v[0], mask=m)
    tl.store(Y + 9 * r + 1, v[1], mask=m)
    tl.store(Y + 9 * r + 2, v[2], mask=m)


@triton.jit
def _volume(X, S, T, V, G, Y, DT, n, scale, ADJOINT: tl.constexpr, B: tl.constexpr):
    r = tl.program_id(0) * B + tl.arange(0, B)
    m = r < n
    i = tl.load(S + r * 3, mask=m, other=0)
    j = tl.load(S + r * 3 + 1, mask=m, other=0)
    k = tl.load(S + r * 3 + 2, mask=m, other=0)
    active = tl.load(V + r, mask=m, other=0).to(tl.float32)
    target = tl.load(T + r, mask=m, other=0.0)
    a = _mul(_edge(X, r, i, m), 1.0 / scale)
    b = _mul(_edge(X, r, j, m), 1.0 / scale)
    c = _mul(_edge(X, r, k, m), 1.0 / scale)
    u = _cross(b, c)
    v = _cross(c, a)
    w = _cross(a, b)
    val = libdevice.tanh(_dot(a, u) / 6.0)
    slope = 1.0 - val * val
    factor = active / (6.0 * scale)
    coeff = factor * (val - target) * slope
    if ADJOINT:
        da = _edge(G, r, i, m)
        db = _edge(G, r, j, m)
        dc = _edge(G, r, k, m)
        change = _dot(da, u) + _dot(db, v) + _dot(dc, w)
        tl.store(DT + r, -change * factor * slope, mask=m)
        adj = factor * slope * (slope - 2.0 * val * (val - target)) * change / 6.0
        du = _add(_cross(db, c), _cross(b, dc))
        dv = _add(_cross(dc, a), _cross(c, da))
        dw = _add(_cross(da, b), _cross(a, db))
        _write(Y, r, _mul(_add(_mul(u, adj), _mul(du, coeff)), 1.0 / scale), m)
        _write(Y + 3, r, _mul(_add(_mul(v, adj), _mul(dv, coeff)), 1.0 / scale), m)
        _write(Y + 6, r, _mul(_add(_mul(w, adj), _mul(dw, coeff)), 1.0 / scale), m)
    else:
        _write(Y, r, _mul(u, coeff), m)
        _write(Y + 3, r, _mul(v, coeff), m)
        _write(Y + 6, r, _mul(w, coeff), m)


def torque(o, x, stars, chi, valid, scale):
    from .dyadic import segment_sum

    n = len(x)
    s = stars.contiguous()
    live = valid.contiguous()

    def evaluate(a, b, g=None):
        edges = torch.empty((n, 3, 3), device=x.device, dtype=x.dtype)
        dt = torch.empty_like(b)
        _volume[(triton.cdiv(n, 64),)](
            a,
            s,
            b,
            live,
            g if g is not None else a,
            edges,
            dt,
            n,
            float(scale),
            g is not None,
            64,
            num_warps=2,
            enable_fp_fusion=False,
        )
        return segment_sum(o, edges, s, n) - edges.sum(1), dt

    class Torque(torch.autograd.Function):
        @staticmethod
        def forward(ctx, pos, target):
            a = pos.contiguous()
            b = target.contiguous()
            ctx.save_for_backward(a, b)
            return evaluate(a, b)[0]

        @staticmethod
        def backward(ctx, grad):
            return evaluate(*ctx.saved_tensors, grad.contiguous())

    return Torque.apply(x, chi)
