# (c) 2026 Vlad-Andrei Pomirleanu
"""Sheet-parallel actions and their exact real adjoints on complete supports."""

import torch
import triton
import triton.language as tl
from triton.language.extra.cuda import libdevice


@triton.jit
def _cross(a, b, c, x, y, z):
    return b * z - c * y, c * x - a * z, a * y - b * x


@triton.jit
def _volume(V, T, U, G, Z, DT, COUNT, ADJ: tl.constexpr, B: tl.constexpr):
    # V is ordered by site, stencil, vector, sheet and component.
    i = tl.program_id(0) * B + tl.arange(0, B)
    ok = i < COUNT
    site = i // 4
    idx = site * 36 + (i % 4) * 3
    a = tl.load(V + idx, mask=ok, other=0.0)
    b = tl.load(V + idx + 1, mask=ok, other=0.0)
    c = tl.load(V + idx + 2, mask=ok, other=0.0)
    d = tl.load(V + idx + 12, mask=ok, other=0.0)
    e = tl.load(V + idx + 13, mask=ok, other=0.0)
    f = tl.load(V + idx + 14, mask=ok, other=0.0)
    g = tl.load(V + idx + 24, mask=ok, other=0.0)
    h = tl.load(V + idx + 25, mask=ok, other=0.0)
    k = tl.load(V + idx + 26, mask=ok, other=0.0)
    p0, p1, p2 = _cross(d, e, f, g, h, k)
    q0, q1, q2 = _cross(g, h, k, a, b, c)
    r0, r1, r2 = _cross(a, b, c, d, e, f)
    t = tl.load(T + site, mask=ok, other=0.0)
    weight = tl.load(U + site, mask=ok, other=0.0)
    s = libdevice.tanh((a * p0 + b * p1 + c * p2) / 6.0)
    slope = 1.0 - s * s
    alpha = (s - t) * slope * weight / 6.0
    if ADJ:
        u0 = tl.load(G + idx, mask=ok, other=0.0)
        u1 = tl.load(G + idx + 1, mask=ok, other=0.0)
        u2 = tl.load(G + idx + 2, mask=ok, other=0.0)
        v0 = tl.load(G + idx + 12, mask=ok, other=0.0)
        v1 = tl.load(G + idx + 13, mask=ok, other=0.0)
        v2 = tl.load(G + idx + 14, mask=ok, other=0.0)
        w0 = tl.load(G + idx + 24, mask=ok, other=0.0)
        w1 = tl.load(G + idx + 25, mask=ok, other=0.0)
        w2 = tl.load(G + idx + 26, mask=ok, other=0.0)
        m = (
            (p0 * u0 + p1 * u1 + p2 * u2)
            + (q0 * v0 + q1 * v1 + q2 * v2)
            + (r0 * w0 + r1 * w1 + r2 * w2)
        )
        tau = m * slope * (slope - 2.0 * s * (s - t)) * weight / 36.0
        x0, x1, x2 = _cross(v0, v1, v2, g, h, k)
        y0, y1, y2 = _cross(d, e, f, w0, w1, w2)
        z0 = tau * p0 + alpha * (x0 + y0)
        z1 = tau * p1 + alpha * (x1 + y1)
        z2 = tau * p2 + alpha * (x2 + y2)
        x0, x1, x2 = _cross(g, h, k, u0, u1, u2)
        y0, y1, y2 = _cross(w0, w1, w2, a, b, c)
        z3 = tau * q0 + alpha * (x0 + y0)
        z4 = tau * q1 + alpha * (x1 + y1)
        z5 = tau * q2 + alpha * (x2 + y2)
        x0, x1, x2 = _cross(u0, u1, u2, d, e, f)
        y0, y1, y2 = _cross(a, b, c, v0, v1, v2)
        z6 = tau * r0 + alpha * (x0 + y0)
        z7 = tau * r1 + alpha * (x1 + y1)
        z8 = tau * r2 + alpha * (x2 + y2)
        tl.store(DT + i, -m * slope * weight / 6.0, mask=ok)
    else:
        z0, z1, z2 = alpha * p0, alpha * p1, alpha * p2
        z3, z4, z5 = alpha * q0, alpha * q1, alpha * q2
        z6, z7, z8 = alpha * r0, alpha * r1, alpha * r2
    tl.store(Z + idx, z0, mask=ok)
    tl.store(Z + idx + 1, z1, mask=ok)
    tl.store(Z + idx + 2, z2, mask=ok)
    tl.store(Z + idx + 12, z3, mask=ok)
    tl.store(Z + idx + 13, z4, mask=ok)
    tl.store(Z + idx + 14, z5, mask=ok)
    tl.store(Z + idx + 24, z6, mask=ok)
    tl.store(Z + idx + 25, z7, mask=ok)
    tl.store(Z + idx + 26, z8, mask=ok)


class Volume(torch.autograd.Function):
    @staticmethod
    def forward(ctx, v, t, u):
        v, t, u = v.contiguous(), t.contiguous(), u.contiguous()
        ctx.save_for_backward(v, t, u)
        z = torch.empty_like(v)
        n = v.numel() // 9
        _volume[(triton.cdiv(n, 128),)](v, t, u, v, z, z, n, False, 128, enable_fp_fusion=False)
        return z

    @staticmethod
    def backward(ctx, g):
        v, t, u = ctx.saved_tensors
        z = torch.empty_like(v)
        dt = t.new_empty((*t.shape, 4))
        n = v.numel() // 9
        _volume[(triton.cdiv(n, 128),)](
            v, t, u, g.contiguous(), z, dt, n, True, 128, enable_fp_fusion=False
        )
        return z, dt.sum(-1), None


@triton.jit
def _force(X, W, D, M, G, OUT, DW, DD, EPS2, RIDGE, N: tl.constexpr, ADJ: tl.constexpr):
    i = tl.program_id(0)
    s = tl.program_id(1)
    j = tl.arange(0, N)
    p = i * N + j
    a = (i * 4 + s) * 3
    b = (j * 4 + s) * 3
    x = tl.load(X + a) - tl.load(X + b)
    y = tl.load(X + a + 1) - tl.load(X + b + 1)
    z = tl.load(X + a + 2) - tl.load(X + b + 2)
    r = tl.sqrt(x * x + y * y + z * z + EPS2)
    w = tl.load(W + p)
    d = tl.load(D + p * 4 + s)
    limit = tl.load(M + p)
    delta = tl.maximum(limit - r, 0.0)
    repulsion = delta * delta / (delta + RIDGE)
    c = (w * (r - d) - repulsion) / r
    if ADJ:
        u = tl.load(G + a)
        v = tl.load(G + a + 1)
        t = tl.load(G + a + 2)
        dot = u * x + v * y + t * z
        tr = j * N + i
        wt = tl.load(W + tr)
        dt = tl.load(D + tr * 4 + s)
        # Exclusion is symmetric. The directed weights need not be equal.
        ct = (wt * (r - dt) - repulsion) / r
        gx = tl.load(G + b)
        gy = tl.load(G + b + 1)
        gz = tl.load(G + b + 2)
        back = gx * x + gy * y + gz * z
        dr = delta * (delta + 2.0 * RIDGE) / ((delta + RIDGE) * (delta + RIDGE))
        factor = (dot * (w + dr - c) - back * (wt + dr - ct)) / (r * r)
        ax = c * u - ct * gx + factor * x
        ay = c * v - ct * gy + factor * y
        az = c * t - ct * gz + factor * z
        tl.store(DW + p * 4 + s, dot * (r - d) / r)
        tl.store(DD + p * 4 + s, -dot * w / r)
    else:
        ax = c * x
        ay = c * y
        az = c * z
    tl.store(OUT + a, tl.sum(ax, axis=0))
    tl.store(OUT + a + 1, tl.sum(ay, axis=0))
    tl.store(OUT + a + 2, tl.sum(az, axis=0))


class Force(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x, w, d, m, eps, ridge):
        x, w, d, m = [v.contiguous() for v in (x, w, d, m)]
        ctx.save_for_backward(x, w, d, m)
        ctx.eps = eps
        ctx.ridge = ridge
        n = len(x)
        out = torch.empty_like(x)
        _force[(n, 4)](
            x, w, d, m, x, out, w, d, eps, ridge, n, False, num_warps=1, enable_fp_fusion=False
        )
        return out

    @staticmethod
    def backward(ctx, g):
        x, w, d, m = ctx.saved_tensors
        out = torch.empty_like(x)
        dw = torch.empty_like(d)
        dd = torch.empty_like(d)
        n = len(x)
        _force[(n, 4)](
            x,
            w,
            d,
            m,
            g.contiguous(),
            out,
            dw,
            dd,
            ctx.eps,
            ctx.ridge,
            n,
            True,
            num_warps=1,
            enable_fp_fusion=False,
        )
        return out, dw.sum(-1), dd, None, None, None


@triton.jit
def _energy(
    R,
    P,
    S,
    D,
    G,
    Y,
    GP,
    GS,
    GD,
    LS,
    LD,
    COUNT,
    WIDTH: tl.constexpr,
    ADJ: tl.constexpr,
    B: tl.constexpr,
):
    t = tl.program_id(0) * B + tl.arange(0, B)
    ok = t < COUNT
    i = t // WIDTH
    r = tl.load(R + t, mask=ok, other=0.0)
    p = tl.load(P + i, mask=ok, other=0.5)
    x = (r - tl.load(S + i, mask=ok, other=0.0)) / LS
    y = (r - tl.load(D + i, mask=ok, other=0.0)) / LD
    sx = tl.sqrt(x * x + 0.0225)
    sy = tl.sqrt(y * y + 0.0225)
    a = tl.log(p) - (sx - 0.15)
    b = libdevice.log1p(-p) - (sy - 0.15)
    u = tl.maximum(a, b)
    short = tl.exp(a - u)
    long = tl.exp(b - u)
    mass = short + long
    if ADJ:
        h = tl.load(G + t, mask=ok, other=0.0) / mass
        v = h * short
        w = h * long
        ds = v * x / (sx * LS)
        dd = w * y / (sy * LD)
        tl.store(Y + t, ds + dd, mask=ok)
        tl.store(GP + t, w / (1.0 - p) - v / p, mask=ok)
        tl.store(GS + t, -ds, mask=ok)
        tl.store(GD + t, -dd, mask=ok)
    else:
        tl.store(Y + t, -u - tl.log(mass), mask=ok)


class Energy(torch.autograd.Function):
    @staticmethod
    def forward(ctx, r, p, s, d, length):
        r, p, s, d = [x.contiguous() for x in (r, p, s, d)]
        ctx.save_for_backward(r, p, s, d)
        ctx.length = length
        width = r.numel() // p.numel()
        out = torch.empty_like(r)
        _energy[(triton.cdiv(r.numel(), 256),)](
            r,
            p,
            s,
            d,
            r,
            out,
            p,
            s,
            d,
            0.45 * length,
            length,
            r.numel(),
            width,
            False,
            256,
            enable_fp_fusion=False,
        )
        return out

    @staticmethod
    def backward(ctx, grad):
        r, p, s, d = ctx.saved_tensors
        width = r.numel() // p.numel()
        out, dp, ds, dd = [torch.empty_like(r) for _ in range(4)]
        _energy[(triton.cdiv(r.numel(), 256),)](
            r,
            p,
            s,
            d,
            grad.contiguous(),
            out,
            dp,
            ds,
            dd,
            0.45 * ctx.length,
            ctx.length,
            r.numel(),
            width,
            True,
            256,
            enable_fp_fusion=False,
        )

        def reduce(v):
            return v.sum(-1, keepdim=True) if width > 1 else v

        return out, reduce(dp), reduce(ds), reduce(dd), None


@triton.jit
def _center(X, L, Z, M, N: tl.constexpr):
    j = tl.program_id(0)
    i = tl.arange(0, N)
    p = i * M + j
    u = tl.load(L + i)
    v = tl.load(X + p)
    mu = tl.sum(u * v, axis=0) / tl.sum(u, axis=0)
    tl.store(Z + p, u * (v - mu))


def center(x, live):
    n = len(x)
    w = x.numel() // n
    x = x.contiguous()
    out = torch.empty_like(x)
    _center[(w,)](x, live.contiguous(), out, w, n, num_warps=1, enable_fp_fusion=False)
    return out


class Center(torch.autograd.Function):
    @staticmethod
    def forward(ctx, x, live):
        ctx.save_for_backward(live)
        return center(x, live)

    @staticmethod
    def backward(ctx, grad):
        return center(grad, ctx.saved_tensors[0]), None
