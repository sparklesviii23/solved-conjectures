# (c) 2026 Vlad-Andrei Pomirleanu
"""Shared pivot products and sparse involution adjoints. Vlad-Andrei Pomirleanu."""

from dataclasses import dataclass

from .dyadic import gather, reduce_sum
from .linalg import cross_inverse
from .ops import chunks


@dataclass
class Support:
    layout: object
    piv: object
    nbr: object
    valid: object
    reverse: object
    tri: object

    def columns(self, o):
        n = self.layout.n
        if self.layout.dense:
            return o.xp.broadcast_to(o.ids(n)[None, :], (n, n))
        return o.cat((o.xp.broadcast_to(self.piv[None, :], (n, len(self.piv))), self.nbr))

    def mask(self, o):
        n = self.layout.n
        if self.layout.dense:
            return o.ids(n)[None, :] != o.ids(n)[:, None]
        return o.cat((self.piv[None, :] != o.ids(n)[:, None], self.valid))


def support(o, b, dynamic=None, chunk=512):
    layout = b["layout"]
    if layout.dense:
        return Support(layout, b["piv"], None, None, None, None)
    n, k = layout.n, layout.k
    fixed = b["static"]
    if dynamic is None:
        dynamic = o.zeros((n, k - fixed.shape[1]), o.index) - 1
    nbr = o.cat((fixed, dynamic))
    valid = nbr >= 0
    nbr = o.xp.where(valid, nbr, 0)
    # reverse is a permutation on all slots. Padding maps to itself.
    rows = o.ids(n)[:, None, None]
    back = valid[..., None] & valid[nbr] & (nbr[nbr] == rows)
    rev = o.cast(o.xp.argmax(o.cast(back, o.i32), axis=-1), o.index)
    reverse = o.xp.where(valid, nbr * k + rev, o.ids(n * k).reshape(n, k)).reshape(-1)
    # tri[i,j,a] is the counterpart of slot a in neighbor row j. k is
    # a sentinel for a missing intersection. All common partners are retained.
    if k > 254:
        raise ValueError("Incidence encoding supports at most 254 slots")
    triangles = []
    for sl in chunks(n, chunk):
        near = nbr[sl]
        other = nbr[near]
        matches = (near[:, None, :, None] == other[:, :, None, :]) & valid[near][:, :, None, :]
        any_match = matches.any(-1) & valid[sl][:, :, None] & valid[sl][:, None, :]
        dest = o.xp.argmax(o.cast(matches, o.i32), axis=-1)
        triangles.append(o.ready(o.cast(o.xp.where(any_match, dest, k), o.xp.uint8)))
    return Support(layout, b["piv"], nbr, valid, reverse, o.cat(triangles, 0))


def _vjp1(o, x, f, adj):
    if o.is_torch:
        if not o.xp.is_grad_enabled() or not x.requires_grad:
            return f(x)

        class Transform(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, v):
                return f(v)

            @staticmethod
            def backward(ctx, grad):
                return adj(grad)

        return Transform.apply(x)
    fn = o.xp.custom_function(f)

    @fn.vjp
    def backward(primals, grad, result):
        return adj(grad)

    return fn(x)


def reverse_edges(o, x, s):
    def flip(a):
        return a.reshape(-1, *a.shape[2:])[s.reverse].reshape(a.shape)

    return _vjp1(o, x, flip, flip)


def neighbors(o, x, s, deterministic=True):
    """Vertex features per edge. The adjoint gathers the reverse star."""
    if not deterministic:
        return x[s.nbr]

    def adjoint(g):
        mask = s.valid.reshape(*s.valid.shape, *([1] * (g.ndim - 2)))
        live = o.xp.where(mask, g, 0.0)
        return reduce_sum(o, reverse_edges(o, live, s), axis=1)

    def forward(y):
        mask = s.valid.reshape(*s.valid.shape, *([1] * (y.ndim - 1)))
        return o.xp.where(mask, y[s.nbr], 0.0)

    return _vjp1(o, x, forward, adjoint)


def transpose(o, h, s):
    if s.layout.dense:
        return h.swapaxes(0, 1)
    p = s.layout.p
    return o.cat((h[:, p : 2 * p], h[:, :p], reverse_edges(o, h[:, 2 * p :], s)), 1)


def _sparse_forward(o, a, b, s, chunk):
    n, k = a.shape[:2]
    if o.device == "cuda" and a.ndim == 3 and k <= 64 and a.shape[-1] <= 64:
        from .cuda_grid import cross_rows

        return cross_rows(a, b, s.nbr, s.tri)
    parts = []
    for sl in chunks(n, chunk):
        col = o.cast(s.tri[sl], o.index)
        selected = b[s.nbr[sl][:, :, None], o.clip(col, 0, k - 1)]
        parts.append(
            o.ready((a[sl][:, None, :, :] * selected * o.float(col < k)[..., None]).sum(2))
        )
    return o.cat(parts, 0)


def sparse_product(o, a, b, s, chunk=512):
    """Restricted A B^T. Recompute the derivative with the same incidence."""

    def f(x, y):
        return _sparse_forward(o, x, y, s, chunk)

    def adj(x, y, g):
        t = lambda z: reverse_edges(o, z, s)
        return f(g, t(y)), f(t(g), t(x))

    if o.is_torch:
        if not o.xp.is_grad_enabled() or not (a.requires_grad or b.requires_grad):
            return f(a, b)

        class Product(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, x, y):
                ctx.save_for_backward(x, y)
                return f(x, y)

            @staticmethod
            def backward(ctx, grad):
                return adj(*ctx.saved_tensors, grad)

        return Product.apply(a, b)
    fn = o.xp.custom_function(f)

    @fn.vjp
    def backward(primals, grad, result):
        return adj(*primals, grad)

    return fn(a, b)


def edge_dot(o, u, v, s, cfg):
    """(N,C,p) factors, evaluated only on selected edges."""
    if s.layout.n <= cfg.chunk or (o.is_torch and o.xp.is_grad_enabled()):
        vv = neighbors(o, v, s, cfg.deterministic)
        return (u[:, None] * vv).sum(-1) * o.float(s.valid)[..., None]
    return o.collect(
        ((u[sl, None] * v[s.nbr[sl]]).sum(-1) * o.float(s.valid[sl])[..., None])
        for sl in chunks(s.layout.n, cfg.chunk)
    )


def sparse_times(o, a, v, s, cfg):
    if s.layout.n <= cfg.chunk or (o.is_torch and o.xp.is_grad_enabled()):
        return (a[..., None] * neighbors(o, v, s, cfg.deterministic)).sum(1)
    return o.collect(
        (a[sl, ..., None] * v[s.nbr[sl]]).sum(1) for sl in chunks(s.layout.n, cfg.chunk)
    )


def factors(o, h, s, cfg):
    """One regularized cross per channel plus an active residual."""
    p = s.layout.p
    c = h[:, :p].swapaxes(1, 2)
    v = h[:, p : 2 * p].swapaxes(1, 2)
    m = gather(o, c, s.piv, cfg.deterministic).swapaxes(0, 1)
    inv = cross_inverse(o, m, cfg)
    u = (c.swapaxes(0, 1) @ inv).swapaxes(0, 1)
    residual = (h[:, 2 * p :] - edge_dot(o, u, v, s, cfg)) * o.float(s.valid)[..., None]
    return u, v, residual


def triangle(o, a, b, s, cfg):
    """Dense quotient or exact product of the represented sparse-plus-cross inputs."""
    if s.layout.dense:
        return (a.moveaxis(-1, 0) @ b.moveaxis(-1, 0).swapaxes(-1, -2)).moveaxis(0, -1)
    d = a.shape[-1]
    u, v, r = factors(o, o.cat((a, b)), s, cfg)
    ua, ub = u[:, :d], u[:, d:]
    va, vb = v[:, :d], v[:, d:]
    ra, rb = r[..., :d], r[..., d:]
    sv = sparse_times(o, r, o.cat((vb, va), 1), s, cfg)
    middle = va.moveaxis(0, -1) @ vb.swapaxes(0, 1)
    left = o.cat((sv[:, :d] + (ua.swapaxes(0, 1) @ middle).swapaxes(0, 1), ua))
    right = o.cat((ub, sv[:, d:]))

    def cols(x, y):
        yp = gather(o, y, s.piv, cfg.deterministic)
        return (x.swapaxes(0, 1) @ yp.moveaxis(0, -1)).moveaxis(0, -1)

    active = edge_dot(o, left, right, s, cfg) + sparse_product(o, ra, rb, s, cfg.chunk)
    return o.cat((cols(left, right), cols(right, left), active), 1)


def columns(o, x, idx, s, deterministic=True):
    """The dense column map repeats one complete row in increasing order."""
    if not s.layout.dense:
        return gather(o, x, idx, deterministic)

    def repeat(v):
        return o.xp.broadcast_to(v[None], (s.layout.n,) + tuple(v.shape))

    if not deterministic:
        return repeat(x)
    return _vjp1(o, x, repeat, lambda g: reduce_sum(o, g, axis=0))
