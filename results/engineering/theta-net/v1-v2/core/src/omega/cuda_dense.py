# (c) 2026 Vlad-Andrei Pomirleanu
"""Small-order geometric kernels and their adjoints. Vlad-Andrei Pomirleanu."""

import torch
import triton
import triton.language as tl


@triton.jit
def _basis(X, G, Y, n, ADJ: tl.constexpr, L: tl.constexpr):
    i = tl.arange(0, L)
    m = i < n
    x = tl.load(X + 3 * i, mask=m, other=0.0)
    y = tl.load(X + 3 * i + 1, mask=m, other=0.0)
    z = tl.load(X + 3 * i + 2, mask=m, other=0.0)
    rx = tl.sqrt(tl.sum(x * x, axis=0) + 1e-10)
    a = x / rx
    alpha = tl.sum(a * y, axis=0)
    u = y - a * alpha
    ry = tl.sqrt(tl.sum(u * u, axis=0) + 1e-10)
    b = u / ry
    beta = tl.sum(a * z, axis=0)
    v = z - a * beta
    gamma = tl.sum(b * v, axis=0)
    w = v - b * gamma
    rz = tl.sqrt(tl.sum(w * w, axis=0) + 1e-10)
    c = w / rz
    if ADJ:
        ga = tl.load(G + 3 * i, mask=m, other=0.0)
        gb = tl.load(G + 3 * i + 1, mask=m, other=0.0)
        gc = tl.load(G + 3 * i + 2, mask=m, other=0.0)
        gw = (gc - c * tl.sum(c * gc, axis=0)) / rz
        dg = tl.sum(b * gw, axis=0)
        gb = gb - gamma * gw - v * dg
        gv = gw - b * dg
        db = tl.sum(a * gv, axis=0)
        ga = ga - beta * gv - z * db
        gz = gv - a * db
        gu = (gb - b * tl.sum(b * gb, axis=0)) / ry
        da = tl.sum(a * gu, axis=0)
        ga = ga - alpha * gu - y * da
        gy = gu - a * da
        gx = (ga - a * tl.sum(a * ga, axis=0)) / rx
        tl.store(Y + 3 * i, gx, mask=m)
        tl.store(Y + 3 * i + 1, gy, mask=m)
        tl.store(Y + 3 * i + 2, gz, mask=m)
    else:
        tl.store(Y + 3 * i, a, mask=m)
        tl.store(Y + 3 * i + 1, b, mask=m)
        tl.store(Y + 3 * i + 2, c, mask=m)


def _orthogonalize(x, g=None):
    out = torch.empty_like(x)
    _basis[(1,)](
        x,
        x if g is None else g.contiguous(),
        out,
        len(x),
        g is not None,
        triton.next_power_of_2(len(x)),
        num_warps=1,
        enable_fp_fusion=False,
    )
    return out


class Basis(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x):
        x = x.contiguous()
        ctx.save_for_backward(x)
        return _orthogonalize(x)

    @staticmethod
    def backward(ctx, grad):
        return _orthogonalize(ctx.saved_tensors[0], grad)


@triton.jit
def _inverse3(A, B):
    r = tl.arange(0, 16)
    i = r // 3
    j = r % 3
    one = (i + 1) % 3
    two = (i + 2) % 3
    col1 = (j + 1) % 3
    col2 = (j + 2) % 3
    a = tl.load(A + 3 * one + col1)
    b = tl.load(A + 3 * two + col2)
    c = tl.load(A + 3 * one + col2)
    d = tl.load(A + 3 * two + col1)
    cof = a * b - c * d
    det = tl.sum(tl.where(i == 0, cof * tl.load(A + j), 0.0), axis=0)
    tl.store(B + 3 * j + i, cof / det, mask=r < 9)


class Inverse3(torch.autograd.Function):
    @staticmethod
    def forward(ctx, a):
        x = torch.empty((3, 3), device=a.device, dtype=a.dtype)
        _inverse3[(1,)](a.contiguous(), x, num_warps=1, enable_fp_fusion=False)
        ctx.save_for_backward(x)
        return x

    @staticmethod
    def backward(ctx, grad):
        y = ctx.saved_tensors[0].T
        return -(y @ grad) @ y


@triton.jit
def _radial(X, W, D, B, G, Y, DW, DD, eps2, n, ADJ: tl.constexpr, L: tl.constexpr):
    i = tl.program_id(0)
    j = tl.arange(0, L)
    ok = j < n
    off = i * n + j
    x = tl.load(X + i * 3) - tl.load(X + j * 3, mask=ok, other=0.0)
    y = tl.load(X + i * 3 + 1) - tl.load(X + j * 3 + 1, mask=ok, other=0.0)
    z = tl.load(X + i * 3 + 2) - tl.load(X + j * 3 + 2, mask=ok, other=0.0)
    r = tl.sqrt(x * x + y * y + z * z + eps2)
    w = tl.load(W + off, mask=ok, other=0.0)
    d = tl.load(D + off, mask=ok, other=0.0)
    b = tl.load(B + off, mask=ok, other=0.0)
    c = (w * (r - d) - 1.75 * tl.maximum(0.0, b - r)) / r
    if ADJ:
        # Keep the two directed rows separate, even at a symmetric metric.
        gx = tl.load(G + i * 3)
        gy = tl.load(G + i * 3 + 1)
        gz = tl.load(G + i * 3 + 2)
        u = gx * x + gy * y + gz * z
        tr = j * n + i
        tw = tl.load(W + tr, mask=ok, other=0.0)
        td = tl.load(D + tr, mask=ok, other=0.0)
        tb = tl.load(B + tr, mask=ok, other=0.0)
        tc = (tw * (r - td) - 1.75 * tl.maximum(0.0, tb - r)) / r
        hx = tl.load(G + 3 * j, mask=ok, other=0.0)
        hy = tl.load(G + 3 * j + 1, mask=ok, other=0.0)
        hz = tl.load(G + 3 * j + 2, mask=ok, other=0.0)
        v = hx * x + hy * y + hz * z
        slope = w * d + tl.where(b >= r, 1.75 * b, 0.0)
        tslope = tw * td + tl.where(tb >= r, 1.75 * tb, 0.0)
        t = (u * slope - v * tslope) / (r * r * r)
        ax = c * gx - tc * hx + t * x
        ay = c * gy - tc * hy + t * y
        az = c * gz - tc * hz + t * z
        tl.store(DW + off, u * (r - d) / r, mask=ok)
        tl.store(DD + off, -u * w / r, mask=ok)
    else:
        ax = c * x
        ay = c * y
        az = c * z
    tl.store(Y + 3 * i, tl.sum(ax, axis=0))
    tl.store(Y + 3 * i + 1, tl.sum(ay, axis=0))
    tl.store(Y + 3 * i + 2, tl.sum(az, axis=0))


class Radial(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x, w, d, b, eps2):
        x, w, d, b = (v.contiguous() for v in (x, w, d, b))
        ctx.save_for_backward(x, w, d, b)
        ctx.eps2 = eps2
        n = len(x)
        out = torch.empty_like(x)
        _radial[(n,)](
            x,
            w,
            d,
            b,
            x,
            out,
            x,
            x,
            eps2,
            n,
            False,
            triton.next_power_of_2(n),
            num_warps=1,
            enable_fp_fusion=False,
        )
        return out

    @staticmethod
    def backward(ctx, grad):
        x, w, d, b = ctx.saved_tensors
        n = len(x)
        dx, dw, dd = (torch.empty_like(v) for v in (x, w, d))
        _radial[(n,)](
            x,
            w,
            d,
            b,
            grad.contiguous(),
            dx,
            dw,
            dd,
            ctx.eps2,
            n,
            True,
            triton.next_power_of_2(n),
            num_warps=1,
            enable_fp_fusion=False,
        )
        return dx, dw, dd, None, None
