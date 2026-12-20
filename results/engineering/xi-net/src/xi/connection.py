# (c) 2026 Vlad-Andrei Pomirleanu
"""Rational frame connection and positive low-rank Poisson form."""

from omega.linalg import tridiagonal
from omega.ops import cross as reference_cross
from omega.geometry import _qr3
from .algebra import cols, transpose
from .capacity import total
from .tiles import tile, width, reduce, scalar_rows, allsum, square


def cross(o, x, y):
    if o.device == "cuda":
        return o.xp.linalg.cross(x, y)
    return reference_cross(o, x, y)


def cayley(o, x):
    if o.device == "cuda":
        from .kernels import Rotation

        return Rotation.apply(x)
    a, b, c = x[..., 0], x[..., 1], x[..., 2]
    zero = a * 0
    skew = o.stack((zero, -c, b, c, zero, -a, -b, a, zero)).reshape(*a.shape, 3, 3)
    q = (x * x).sum(-1)[..., None, None]
    return ((1.0 - q) * o.eye(3) + 2.0 * skew + 2.0 * x[..., None] * x[..., None, :]) / (1.0 + q)


def poisson(o, b, rhs):
    """Apply (T+UU^T)^-1 with the stored positive Schur complement."""
    n = len(rhs)
    m = width(n)
    diag = o.cat((b["diag"], o.zeros((m - n,)) + 1), 0) if n != m else b["diag"]
    x = tridiagonal(o, diag, tile(o, b["off"], size=m - 1), tile(o, rhs))
    return (x - tile(o, b["wood"]) @ (tile(o, b["u"]).T @ x))[:n]


def synchronize(o, b, s, omega, weight):
    n = len(omega)
    relative = cayley(o, omega)
    rotation = b["tree"]
    # Each iteration retracts the skew part of a weighted consistency residual.
    if o.device == "cuda" and n <= 64:
        m = width(n)
        operator = (
            square(o, relative * weight[..., None, None]).swapaxes(1, 2).reshape(m * 3, m * 3)
        )
    for _ in range(2):
        if o.device == "cuda" and n <= 64:
            action = operator @ tile(o, rotation).swapaxes(1, 2).reshape(m * 3, 3)
            avg = action.reshape(m, 3, 3)[:n].swapaxes(1, 2)
        else:
            agreement = cols(o, rotation, s) @ relative.swapaxes(-1, -2)
            avg = scalar_rows(o, weight[..., None, None] * agreement)
        update = rotation.swapaxes(-1, -2) @ avg
        skew = update - update.swapaxes(-1, -2)
        axis = o.stack((skew[:, 2, 1], skew[:, 0, 2], skew[:, 1, 0]))
        rotation = rotation @ cayley(o, 0.125 * axis)
    return rotation


def cartan(o, b, s, read, valid, d):
    xp = o.xp
    n = len(read)
    y = square(o, read) if n <= 64 else tile(o, read)
    raw = xp.tanh(y[..., 3:9])[:n, : read.shape[1]]
    conf = (0.05 + xp.sigmoid(y[..., 9])[:n, : read.shape[1]]) * valid
    conf = 0.5 * (conf + transpose(o, conf, s))
    mass = 1e-4 + scalar_rows(o, conf)
    w = conf * xp.rsqrt(mass[:, None] * cols(o, mass, s) + 1e-8)
    q = synchronize(o, b, s, 0.5 * raw[..., :3], w)
    scaled = raw[..., 3:] * d[..., None]
    direct = ((square(o, scaled) if n <= 64 else tile(o, scaled)) @ tile(o, q).swapaxes(1, 2))[
        :n, : read.shape[1]
    ]
    vector = 0.5 * (direct - transpose(o, direct, s))
    divergence = scalar_rows(o, w[..., None] * vector)
    return poisson(o, b, divergence), q


def center(o, x, live):
    if o.device == "cuda" and len(x) <= 256:
        from .dense import Center

        return Center.apply(tile(o, x), tile(o, live))[: len(x)]
    weight = live.reshape(len(live), *([1] * (x.ndim - 1)))
    return (x - reduce(o, x * weight) / live.sum()) * weight


def spectral(o, b, s, d, base, probe):
    """Schoenberg action, two shifted subspace steps and a positive energy map."""
    live = o.float(b["live"])
    n = len(live)
    count = live.sum()

    def centered(x):
        return center(o, x, live)

    if n <= 512:
        if n <= 64:
            q = d * d
        else:
            width = s.nbr.shape[1]
            j = o.xp.where(s.valid, s.nbr, n + o.ids(width)[None, :])
            init = o.cat((base * base, o.zeros((n, width))))
            if o.device == "cuda":
                from .kernels import Insertion

                q = Insertion.apply(base * base, s.nbr, s.valid, d * d)
            elif o.is_torch:
                q = init.scatter(1, j, d * d)[:, :n]
            else:
                q = o.xp.put_along_axis(init, j, d * d, 1)[:, :n]
        q = 0.5 * (q + q.T) * (live[:, None] * live[None, :])
        q = square(o, q)
        live = tile(o, live)
        probe = tile(o, probe)
        shift0 = q.sum() / (count * count)

        def apply(z):
            return -0.5 * centered(q @ centered(z))
    else:
        # Fixed landmark partition of unity and an exact observed-edge correction.
        l = o.softmax(-b["landmarks"] * 0.5)
        r = 1.58**2 * (b["landmarks"] + 0.05) ** (4.0 / 3.0) * 0.5
        pred = (l[:, None] * cols(o, r, s) + r[:, None] * cols(o, l, s)).sum(-1)
        residual = (d * d - pred) * o.float(s.valid)
        shift0 = (2 * (l.sum(0) * r.sum(0)).sum() + residual.sum()) / (count * count)

        def apply(v):
            z = centered(v)
            y = l @ (r.T @ z) + r @ (l.T @ z) + (residual[..., None] * cols(o, z, s)).sum(1)
            return -0.5 * centered(y)

    basis = _qr3(o, centered(probe))
    if b["task"] == "D":
        measured = centered(tile(o, b["modes"].reshape(n, -1)))

        def action(v):
            z = centered(v)
            gram = 62.5 * (0.25 * (measured @ (measured.T @ z)) - 0.09 * z)
            return 0.75 * gram + 0.25 * apply(z)

        shift = 0.005
    else:
        action = apply
        shift = 0.05
    for _ in range(2):
        basis = _qr3(o, action(basis) + shift * count * shift0 * basis)
    energy = (basis * action(basis)).sum(0)
    power = 0.5 * (energy + o.xp.sqrt(energy * energy + 1e-4))
    return basis[:n] * o.xp.sqrt(power + 1e-4), basis[:n]


def oriented_deltas(o, b, x):
    """Local stars and chord quartets. The input has shape (N,M,3)."""
    n, sheets = x.shape[:2]
    if "stencil" in b:
        size = width(n)
        stencil = tile(o, tile(o, b["stencil"]), 3).reshape(-1, size)
        delta = (stencil @ tile(o, x).reshape(size, -1)).reshape(size, 2, 3, sheets, 3)[:n]

        def adjoint(y):
            return (stencil.T @ tile(o, y).reshape(size * 6, -1)).reshape(size, sheets, 3)[:n]
    else:
        from omega.pairs import _vjp1

        def pull(z):
            table = z[b["quads"]]
            return table[:, :, 1:] - table[:, :, :1]

        def adjoint(y):
            value = o.cat((-y.sum(2, keepdims=True), y), 2).reshape(-1, sheets, 3)
            return o.cat((value, o.zeros((1, sheets, 3))), 0)[b["incidence"]].sum(1)

        delta = _vjp1(o, x, pull, adjoint)
    return delta, adjoint


def oriented(o, b, x):
    v, adjoint = oriented_deltas(o, b, x)
    a, d, e = [v[:, :, j] for j in range(3)]
    p = cross(o, d, e)
    return (a * p).sum(-1) / 6.0, (p, cross(o, e, a), cross(o, a, d)), adjoint


def torque(o, b, x, target, length):
    if o.device == "cuda" and x.shape[1] == 4:
        from .dense import Volume

        delta, adjoint = oriented_deltas(o, b, x / length)
        y = adjoint(Volume.apply(delta, target, b["turn"]))
    else:
        v, j, adjoint = oriented(o, b, x / length)
        t = o.xp.tanh(v)
        factor = ((t - target[..., None]) * (1.0 - t * t) * b["turn"][..., None]) / 6.0
        y = adjoint(o.stack(j, 2) * factor[:, :, None, :, None])
    return length * y * o.xp.rsqrt(1.0 + (y * y).sum(-1, keepdims=True))


def orient(o, b, x, target, length):
    v = oriented(o, b, o.stop(x[:, None]) / length)[0][..., 0]
    score = (o.xp.tanh(v) * o.stop(target) * b["turn"]).sum()
    return o.xp.where(score < 0.0, -x, x)
