# (c) 2026 Vlad-Andrei Pomirleanu
"""Two centered block powers, positive Ritz lengths and a proper frame change."""

from omega.ops import cross
from omega.linalg import ridge_inverse
from omega.pairs import neighbors


def center(z):
    return z - z.mean(0)


def qr_frame(o, y):
    """Thin Householder QR for three columns. Each diagonal has positive sign."""
    xp = o.xp
    u = []
    signs = []
    for j in range(3):
        v = y[:, 0]
        length = xp.sqrt((v * v).sum() + 1.0e-20)
        sign = xp.where(v[0] >= 0.0, -1.0, 1.0)
        w = o.cat(((v[:1] - sign * length), v[1:]), 0)
        w = w * xp.rsqrt((w * w).sum() + 1.0e-28)
        u.append(w)
        signs.append(sign)
        if j < 2:
            tail = y[:, 1:]
            y = (tail - 2 * w[:, None] * (w[:, None] * tail).sum(0))[1:, :]
    q = o.eye(3) * o.stack(signs)[None, :]
    for j in (2, 1, 0):
        w = u[j]
        if j == 2:
            q = o.cat((q[2:], o.zeros((len(w) - 1, 3))), 0)
        else:
            q = o.cat(((o.eye(3) * o.stack(signs)[None, :])[j : j + 1], q), 0)
        q = q - 2 * w[:, None] * (w[:, None] * q).sum(0)
    # A polar correction cancels the leading orthogonality defect.
    return q + 0.5 * q @ (o.eye(3) - q.T @ q)


def adjugate_t(o, m):
    return o.stack((cross(o, m[1], m[2]), cross(o, m[2], m[0]), cross(o, m[0], m[1])), 0)


def proper_pair(o, x, y):
    """Polar alignment in the positive orientation of the chosen Ritz basis."""
    xp = o.xp
    c = x.T @ y
    sign = xp.where((c[0] * cross(o, c[1], c[2])).sum() < 0, -1.0, 1.0)
    flip = o.stack((sign * 0 + 1, sign * 0 + 1, sign))
    r = c * flip
    r = r * xp.rsqrt((r * r).sum() + 1.0e-24)
    for _ in range(5):
        h = adjugate_t(o, r)
        it = h / o.clip((h[0] * r[0]).sum(), 1.0e-20, 1.0e20)
        g = xp.sqrt(xp.sqrt(((it * it).sum() + 1.0e-30) / ((r * r).sum() + 1.0e-30)))
        r = 0.5 * (g * r + it / g)
    return x @ r, y * flip, r


def dense_centered(d2, v):
    return -0.5 * center(d2 @ center(v))


def anchored(o, cross_squared, s, ridge=0.0004):
    """C W* C^T with a symmetric Tikhonov inverse, plus the exact slot residual."""
    p = s.layout.p
    c = cross_squared[:, :p]
    from omega.dyadic import gather
    block = gather(o, c, s.piv)
    block = 0.5 * (block + block.T)
    damp = ridge * ((block * block).sum() / p + 1.0e-9)
    inv = ridge_inverse(o, block, damp, True)
    h = c @ (0.5 * (inv + inv.T))
    predicted = (h[:, None, :] * neighbors(o, c, s)).sum(-1)
    a = getattr(s.layout, "a", p)
    residual = (cross_squared[:, a:] - predicted) * o.float(s.valid)
    if a > p:
        ids = s.lp.reshape(-1)
        local_index = o.ids(len(c)) // 64

        def local(v):
            z = gather(o, v, ids).reshape(-1, a - p, v.shape[1])
            z = o.xp.broadcast_to(z[:,None],(len(z),64,*z.shape[1:]))
            return z.reshape(-1,a-p,v.shape[1])[:len(v)]

        local_delta = (cross_squared[:, p:a] - (h[:, None, :] * local(c)).sum(-1)) * o.float(
            s.lv[local_index]
        )

    def product(v):
        a = center(v)
        correction = (residual[..., None] * neighbors(o, a, s)).sum(1)
        if getattr(s.layout, "local", 0):
            correction = correction + (local_delta[..., None] * local(a)).sum(1)
        return -0.5 * center(h @ (c.T @ a) + correction)

    return product


def spectral_seed(o, s, d0, initial, alpha):
    """Return a blended, centered 3-space seed in a common proper gauge."""
    xp = o.xp
    x = center(initial)
    squared = d0 * d0
    if len(initial) <= 512:
        apply = lambda v: dense_centered(squared, v)
    else:
        apply = anchored(o, squared, s)
    # A shift by a scalar identity on the centered space preserves its
    # eigenvectors. The final Ritz lengths use the unshifted operator.
    shift = 0.16 * (x * x).sum()
    q = x
    if o.device == "metal" and len(x) <= 512:
        from .metal_small import frame
        for _ in range(2):
            q = frame(apply(q) + shift*q)
    else:
        for _ in range(2):
            q = qr_frame(o, apply(q) + shift*q)
    ray = (q * apply(q)).sum(0)
    trace = (x * x).sum()
    delta = 0.01 * trace
    positive = 0.5 * (ray + xp.sqrt(ray * ray + delta * delta))
    y = center(q * xp.sqrt(positive + 1.0e-4 * trace)[None, :])
    # Normalize the signed Ritz solution before mixing to keep the metric scale.
    y = y * xp.sqrt(trace / ((y * y).sum() + 1.0e-9))
    if o.device == "metal":
        from .metal_small import polar
        return initial + alpha * (y @ polar(x.T@y).T - x)
    source, target, r = proper_pair(o, x, y)
    # Compose the inverse proper frame change analytically. The common
    # translation leaves every displacement and oriented volume invariant.
    return initial + alpha * (target @ r.T - x)
