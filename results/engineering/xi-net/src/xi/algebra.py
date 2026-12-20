# (c) 2026 Vlad-Andrei Pomirleanu
"""Restricted jets with a lossless active-edge defect."""

from dataclasses import dataclass
from omega.config import Layout
from omega.pairs import Support, neighbors, reverse_edges
from omega.ops import chunks
from .capacity import total


def transpose(o, x, s):
    if s.layout.dense:
        return x.swapaxes(0, 1)
    return reverse_edges(o, x, s)


def cols(o, x, s):
    if s.layout.dense:
        return x[None]
    return neighbors(o, x, s)


def topology(o, idx, valid, dense=False):
    """A symmetric simple support. Invalid slots are fixed points of reversal."""
    n, k = idx.shape
    layout = Layout(n, 0, k, dense)
    if dense:
        return Support(layout, None, idx, valid, None, None)
    ids = o.ids(n)
    # Row lists can contain the diagonal. Each invalid slot has a private key.
    if n <= 512:
        xp = o.xp
        slots = xp.broadcast_to(o.ids(k)[None, :], (n, k))
        keys = xp.where(valid, idx, n + slots)
        dest = o.zeros((n, n + k), o.index) + k
        if o.device == "cuda":
            from .kernels import write_rows

            lookup = write_rows(dest, idx, valid, slots)
        elif o.is_torch:
            lookup = dest.scatter(1, keys, slots)
        else:
            lookup = xp.put_along_axis(dest, keys, slots, 1)
        back = lookup[idx, ids[:, None]]
        perm = xp.where(valid, idx * k + back, ids[:, None] * k + slots)
        # A compact table suffices for the adjoint, including the missing-slot sentinel.
        table = lookup[idx[:, :, None], idx[:, None, :]]
        tri = o.cast(xp.where(valid[:, :, None] & valid[:, None, :], table, k), xp.uint8)
    else:
        if o.device == "cuda":
            from .kernels import incidence

            perm, tri = incidence(idx, valid)
        elif o.device == "metal":
            from .metal import incidence

            perm, tri = incidence(idx, valid)
        else:
            perm, tri = bounded_incidence(o, idx, valid)
    return Support(layout, None, idx, valid, perm.reshape(-1), tri)


def bounded_incidence(o, idx, valid):
    n, k = idx.shape
    xp = o.xp
    rows = o.ids(n)[:, None, None]
    back = xp.argmax(o.cast(valid[idx] & (idx[idx] == rows), o.i32), axis=-1)
    perm = xp.where(valid, idx * k + o.cast(back, o.index), o.ids(n * k).reshape(n, k))
    out = []
    for sl in chunks(n, 256):
        a = idx[sl]
        va = valid[sl]
        hit = (a[:, None, :, None] == idx[a][:, :, None, :]) & valid[a][:, :, None, :]
        pos = xp.argmax(o.cast(hit, o.i32), axis=-1)
        ok = hit.any(-1) & va[:, None, :] & va[:, :, None]
        out.append(o.ready(o.cast(xp.where(ok, pos, k), xp.uint8)))
    return perm, o.cat(out, 0)


def edge(o, l, r, s):
    """Restricted row products. Factors have axes (site, channel, rank)."""
    if s.layout.dense:
        a = l.swapaxes(0, 1)
        b = r.swapaxes(0, 1)
        return (a @ b.swapaxes(-1, -2)).swapaxes(0, 1).swapaxes(1, 2) * o.float(s.valid)[..., None]
    return (l[:, None] * cols(o, r, s)).sum(-1) * o.float(s.valid)[..., None]


@dataclass
class Jet:
    l: object
    r: object
    residual: object
    active: object = None

    def value(self, o, s):
        if self.active is not None:
            return self.active
        return edge(o, self.l, self.r, s) + self.residual

    def flip(self, o, s):
        return Jet(self.r, self.l, transpose(o, self.residual, s))

    def apply(self, o, s, phi, l, r):
        return rescue(o, s, phi(self.value(o, s)), l, r)


def rescue(o, s, value, l, r):
    return Jet(l, r, value * o.float(s.valid)[..., None] - edge(o, l, r, s))


def _common(o, s, a, b):
    n, k, c = a.shape
    if o.device == "cuda":
        from .kernels import intersections

        return intersections(a, b, s.nbr, s.tri)
    parts = []
    for sl in chunks(n, 1024):
        t = o.cast(s.tri[sl], o.index)
        y = b[s.nbr[sl][:, :, None], o.clip(t, 0, k - 1)]
        z = a[sl][:, None, :, :] * y * o.float(t < k)[..., None]
        parts.append(o.ready(total(o, z.reshape(-1, k, c), 1).reshape(-1, k, c)))
    return o.cat(parts, 0)


def common(o, s, a, b):
    """All common neighbors, with an adjoint on the same permutation."""

    def f(x, y):
        return _common(o, s, x, y)

    def adj(x, y, g):
        t = lambda z: transpose(o, z, s)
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
            def backward(ctx, g):
                return adj(*ctx.saved_tensors, g)

        return Product.apply(a, b)
    fn = o.xp.custom_function(f)

    @fn.vjp
    def backward(primals, grad, result):
        return adj(*primals, grad)

    return fn(a, b)


def waves(o, s, a, b):
    """The common-neighbor term is the only term absent from these waves."""
    m = total(o, a.r[..., None] * b.r[:, :, None, :], 0)
    # Batch over channels, contract over the sample rank.
    head = (a.l.swapaxes(0, 1) @ m).swapaxes(0, 1)
    both = o.cat((a.residual, b.residual), 2)
    factors = o.cat((b.r, a.r), 1)
    z = total(o, both[..., None] * cols(o, factors, s), 1)
    c = a.l.shape[1]
    return o.cat((head + z[:, :c], a.l)), o.cat((b.l, z[:, c:]))


def triangle(o, s, a, b, wp, wq, incoming=False, retain=True):
    """Product on a fixed support, followed by learned compression and defect rescue."""
    if incoming:
        a, b = a.flip(o, s), b.flip(o, s)
    if s.layout.dense:
        x = a.value(o, s).swapaxes(1, 2).swapaxes(0, 1)
        y = b.value(o, s).swapaxes(1, 2).swapaxes(0, 1)
        h = (x @ y.swapaxes(-1, -2)).swapaxes(0, 1).swapaxes(1, 2)
        p0 = (x @ b.r.swapaxes(0, 1)).swapaxes(0, 1)
        q1 = (
            (y - b.l.swapaxes(0, 1) @ b.r.swapaxes(0, 1).swapaxes(-1, -2)) @ a.r.swapaxes(0, 1)
        ).swapaxes(0, 1)
        p, q = o.cat((p0, a.l)), o.cat((b.l, q1))
    else:
        p, q = waves(o, s, a, b)
        h = edge(o, p, q, s) + common(o, s, a.residual, b.residual)
    l, r = p @ wp, q @ wq
    if not retain:
        return Jet(l, r, h * 0)
    z = rescue(o, s, h, l, r)
    z.active = h * o.float(s.valid)[..., None]
    return z


def bidirectional(o, s, x, y, l, r, wp, wq, retain=True):
    """Stack the two orientations in the channel axis."""
    if len(x) <= 64:
        return complete_chart(o, s, x, y, l, r, wp, wq, retain)
    c = x.shape[-1]
    a, b = rescue(o, s, x, l[:, :c], r[:, :c]), rescue(o, s, y, l[:, c:], r[:, c:])

    def join(v):
        return Jet(
            o.cat((v.l, v.r), 1),
            o.cat((v.r, v.l), 1),
            o.cat((v.residual, transpose(o, v.residual, s)), 2),
        )

    return triangle(o, s, join(a), join(b), wp, wq, retain)


def complete_chart(o, s, x, y, l, r, wp, wq, retain):
    """Two-term floating point split. Only the leading term needs a rank expansion.
    The remainder lives entirely in the full sparse ideal.
    """

    def pair(z):
        return o.cat((z, z.swapaxes(0, 1)), 2)

    def orient(u, v):
        return o.cat((u, v), 1)

    def rows(h):
        return h.swapaxes(1, 2).swapaxes(0, 1)

    def cols(z):
        return z.swapaxes(0, 1).swapaxes(1, 2)

    def mm(a, b):
        return cols(rows(a) @ rows(b).swapaxes(-1, -2))

    x, y = pair(x), pair(y)
    la, ra = orient(l[:, :1], r[:, :1]), orient(r[:, :1], l[:, :1])
    lb, rb = orient(l[:, 1:], r[:, 1:]), orient(r[:, 1:], l[:, 1:])
    # Both layouts can contract the entire row when computing the new global factors.
    p = (rows(x) @ rb.swapaxes(0, 1)).swapaxes(0, 1)
    defect = rows(y) - lb.swapaxes(0, 1) @ rb.swapaxes(0, 1).swapaxes(-1, -2)
    q = (defect @ ra.swapaxes(0, 1)).swapaxes(0, 1)
    left = o.cat((p, la)) @ wp
    right = o.cat((lb, q)) @ wq
    if not retain:
        return Jet(left, right, x * 0)
    a = o.stop(o.xp.round(x * 512.0) / 512.0)
    b = o.stop(o.xp.round(y * 512.0) / 512.0)
    if s.layout.dense:
        lead = mm(a, b)
    else:

        def fixed(t):
            return o.stop(o.xp.round(t * 16.0) / 16.0)

        xa = rescue(o, s, a, fixed(la), fixed(ra))
        xb = rescue(o, s, b, fixed(lb), fixed(rb))
        u, v = waves(o, s, xa, xb)
        lead = edge(o, u, v, s) + common(o, s, xa.residual, xb.residual)
    # x y^T = a b^T + (x-a) y^T + a (y-b)^T. Both tails are retained.
    h = lead + (mm(x - a, y) + mm(a, y - b))
    if s.layout.dense:
        return Jet(left, right, None, h)
    z = rescue(o, s, h, left, right)
    z.active = h
    return z
