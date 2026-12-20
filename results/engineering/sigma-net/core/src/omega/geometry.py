# (c) 2026 Vlad-Andrei Pomirleanu
"""Oriented volume, dual metric forces and a multiscale preconditioner."""

from .dyadic import gather, segment_sum
from .linalg import Woodbury, cross_inverse
from .ops import chunks, cross, norm, rms, unit
from .pairs import _vjp1, columns, neighbors, transpose
from .projection import project
from .transport import geodesic


def centered(x):
    return x - x.mean(0)


def length_scale(b):
    return {"R1": 6.0, "R2": 1.4, "A": 1.5, "D": 3.0}[b["task"]]


def volume(o, x, stars, deterministic=True):
    """Oriented conformal pseudoscalar divided by six, in the Euclidean chart."""
    edge = gather(o, x, stars, deterministic) - x[:, None]
    return (edge[:, 0] * cross(o, edge[:, 1], edge[:, 2])).sum(-1) / 6


def _assemble(o, values, index, n):
    if o.is_torch:

        class Scatter(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, v):
                return segment_sum(o, v, index, n)

            @staticmethod
            def backward(ctx, grad):
                return grad[index]

        return Scatter.apply(values)

    @o.xp.custom_function
    def add(v):
        return segment_sum(o, v, index, n)

    @add.vjp
    def adjoint(primals, grad, result):
        return grad[index]

    return add(values)


def torque(o, x, stars, target, valid, scale, deterministic=True):
    """Gradient of a bounded signed-volume error. Include the center reaction."""
    if o.device == "cuda" and deterministic:
        from .cuda_volume import torque as fused

        return fused(o, x, stars, target, valid, scale)
    e = (gather(o, x, stars, deterministic) - x[:, None]) / scale
    a, b, c = e[:, 0], e[:, 1], e[:, 2]
    v = o.xp.tanh((a * cross(o, b, c)).sum(-1) / 6)
    weight = (v - target) * (1 - v * v) * o.float(valid) / (6 * scale)
    g = o.stack((cross(o, b, c), cross(o, c, a), cross(o, a, b)), 1) * weight[:, None, None]
    return _assemble(o, g, stars, len(x)) - g.sum(1)


def orient(o, x, stars, predicted, valid, scale):
    """Pick the lower squared signed-volume error of the two reflected candidates."""
    v = o.xp.tanh(volume(o, o.stop(x) / scale, stars))
    score = (o.float(valid) * v * o.stop(predicted)).sum()
    return o.xp.where(score < 0, -x, x)


def _qr3(o, x):
    if o.device == "cuda" and len(x) <= 256:
        from .cuda_dense import Basis

        return Basis.apply(x)
    a = unit(o, x[:, 0], 1e-10)
    y = x[:, 1] - a * (a * x[:, 1]).sum()
    b = unit(o, y, 1e-10)
    v = x[:, 2] - a * (a * x[:, 2]).sum()
    c = unit(o, v - b * (b * v).sum(), 1e-10)
    return o.stack((a, b, c))


def _cols(o, x, s, cfg):
    if s.layout.dense:
        return x[None]
    p = gather(o, x, s.piv, cfg.deterministic)
    static = o.xp.broadcast_to(p[None], (s.layout.n,) + tuple(p.shape))
    return o.cat((static, neighbors(o, x, s, cfg.deterministic)), 1)


def spectral(o, d, probe, s, cfg, observations=None):
    """Apply the double-centered metric by columns, with a sparse correction."""
    q = d * d
    if s.layout.dense:

        def apply(v):
            return -0.5 * centered(q @ centered(v))
    else:
        p = s.layout.p
        c = q[:, :p]
        m = gather(o, c, s.piv, cfg.deterministic)
        w = cross_inverse(o, 0.5 * (m + m.T), cfg)
        u = c @ (0.5 * (w + w.T))
        r = q[:, p:] - (u[:, None] * neighbors(o, c, s, cfg.deterministic)).sum(-1)
        r = r * o.float(s.valid)

        def apply(v):
            z = centered(v)
            y = u @ (c.T @ z) + (r[..., None] * neighbors(o, z, s, cfg.deterministic)).sum(1)
            return -0.5 * centered(y)

    basis = _qr3(o, centered(probe))
    if observations is not None:
        measured = centered(observations.reshape(len(d), -1))

        def action(v):
            z = centered(v)
            gram = 10 * 2.5**2 * ((measured @ (measured.T @ z)) * 0.25 - 0.3**2 * z)
            return 0.75 * gram + 0.25 * apply(z)

        shift = 0.005
    else:
        action = apply
        shift = 0.05
    for _ in range(2):
        basis = _qr3(o, action(basis) + shift * len(d) * q.mean() * basis)
    energy = (basis * action(basis)).sum(0)
    # Smooth positive part with a small floor for a deficient projected metric.
    power = 0.5 * (energy + o.xp.sqrt(energy * energy + 1e-4))
    return basis * o.xp.sqrt(power + 1e-4), basis


def nonbonded(o, b, j):
    i = o.ids(len(j))[:, None]
    bonded = (b["bonds"][:, None, :] == j[..., None]).any(-1)
    return (j != i) & (~bonded)


def cutoff(o, b, j):
    """Radii apply to nonbonded sites only, including the final projection."""
    return 0.65 * (b["radii"][:, None] + b["radii"][j]) * o.float(nonbonded(o, b, j))


def repulsive(o, r, minimum):
    return o.clip(minimum - r, 0.0, 1e6)


def _place(o, b, value):
    """Inject pivot rows. The adjoint reads each distinct pivot once."""
    ids = b["position"]
    shape = (len(ids),) + (1,) * (value.ndim - 1)

    def place(x):
        return o.float(ids >= 0).reshape(shape) * x[o.clip(ids, 0, len(value) - 1)]

    return _vjp1(o, value, place, lambda grad: grad[b["piv"]])


def _reaction(o, b, s, values):
    # Dense and local slots are reciprocal. Pivot columns also need the
    # equal and opposite force (or degree) on the anchor.
    if s.layout.dense:
        return values.sum(1)
    p = s.layout.p
    anchor = values[:, :p].sum(0)
    return values.sum(1) + _place(o, b, anchor)


def force_sum(o, b, s, values):
    if s.layout.dense:
        return values.sum(1)
    p = s.layout.p
    pivot = values[:, :p].sum(0)
    return values.sum(1) - _place(o, b, pivot)


def metric(o, b, h, s, w, cfg):
    """Return the padded pair head. Mandatory edges receive a local length prior."""
    n, p = s.layout.n, s.layout.p
    j = s.columns(o)
    mask = s.mask(o)
    if o.lean and not s.layout.dense:
        k = s.layout.k

        def block(sl):
            rev = s.reverse.reshape(n, k)[sl]
            e = h[sl, 2 * p :] + h[rev // k, 2 * p + (rev % k)]
            c = h[sl, :p] + h[sl, p : 2 * p]
            return project(o, rms(o, o.cat((c, e), 1)), w["metric"])

        raw = o.collect(block(sl) for sl in chunks(n, cfg.chunk))
    else:
        z = h + transpose(o, h, s)
        if not s.layout.dense:
            z = o.cat((z[:, :p], z[:, 2 * p :]), 1)
        raw = project(o, rms(o, z), w["metric"])
    bond = ~nonbonded(o, b, j)
    if s.layout.dense:
        path = o.float(b["paths"])
    else:
        i = o.ids(n)[:, None]
        slots = j[:, p:]
        g = o.float(geodesic(o, b, i, slots))
        if b["task"] != "R2":
            g = o.xp.minimum(g, o.float(o.xp.abs(slots - i)))
        path = o.cat((o.float(b["paths"]), g))
    if b["task"] == "D":
        mi = b["modes"]
        # Each of the four observed projections has variance
        # ||x_i-x_j||^2/(10*2.5^2) + 2*0.3^2 under the specified design.
        second = ((mi[:, None] - mi[j]) ** 2).sum(-1).sum(-1) * 0.25
        prior = 2.5 * o.xp.sqrt(10 * o.clip(second - 2 * 0.3**2, 1e-5, 1e6))
        bond = mask & False
    else:
        local = b["cov"][:, None] + b["cov"][j]
        if b["task"] == "R2":
            # Use a short-range angular prior and a graph-distance extension.
            prior = local + 0.84 * (path - 1)
        elif b["task"] == "R1":
            gap = o.float(o.xp.abs(j - o.ids(n)[:, None]))
            # A persistent chain is locally straight and bends at longer
            # separations. Blend the contour prior with graph shortcuts.
            u = gap - 1
            arc = 6 * gap * o.xp.rsqrt(1 + 0.12 * u + (u / 6) ** 2)
            remote = 10 * o.xp.sqrt(path + 1.0)
            mix = o.clip((gap - 4) / 12, 0.0, 0.65)
            prior = arc + mix * (remote - arc)
        else:
            prior = 1.85 * o.xp.sqrt(path + 0.1)
        prior = o.xp.where(bond, local, prior)
    # Different graph scales have separate calibration offsets. Dyadic
    # distance bands depend only on paths and the required edges.
    band = o.cast(~bond, o.index) * (
        1 + o.cast(path > 2, o.index) + o.cast(path > 4, o.index) + o.cast(path > 8, o.index)
    )
    raw = raw + gather(o, w["metric_bias"], band, cfg.deterministic)
    amplitude = o.xp.where(bond, 0.18, 0.88)
    if b["task"] == "R1":
        amplitude = o.xp.where(gap <= 4, 0.18, amplitude)
    # A relative residual has unit slope at the origin. Its smooth
    # square-root map is strictly positive and avoids an exponential tail.
    a = amplitude * o.xp.tanh(raw[..., 0])
    d = prior * (o.xp.sqrt(1 + a * a) + a) * o.float(mask)
    return j, d, raw[..., 1], raw[..., 2], mask, bond


def _precondition(o, b, s, degree, w, basis, cfg):
    if not cfg.use_preconditioner:
        return lambda g: g / degree[:, None]
    link = 0.55 * b["chain"]
    zero = degree[:1] * 0
    diag = degree + o.cat((zero, link), 0) + o.cat((link, zero), 0)
    if s.layout.dense:
        # Three leverage modes. The dense quotient needs no pivot inverse.
        u = basis
        weight = o.xp.broadcast_to(0.1 * degree.mean(), (3,))
    else:
        # A rank-p penalty on anchor-to-barycenter differences. Other graph
        # edges still enter the full force and its diagonal majorant.
        p = s.layout.p
        pivot = w[:, :p]
        mass = pivot.sum(0) + 1e-5
        u = o.float(b["position"][:, None] == o.ids(p)[None, :]) - pivot / mass[None]
        weight = 0.12 * mass
    return Woodbury(o, diag, -link, u, weight)


def chebyshev(steps, lower=0.15, upper=2.35):
    """Coefficients of the semi-iteration on a fixed positive interval."""
    mid = (upper + lower) / 2
    radius = (upper - lower) / 2
    alpha = 1 / mid
    yield alpha, 0.0
    for k in range(1, steps):
        gamma = radius**2 * alpha / (2 if k == 1 else 4)
        alpha = 1 / (mid - gamma)
        yield alpha, alpha * gamma


def refine(o, b, x, basis, metric_data, chi, s, cfg):
    j, d, local, glob, mask, bond = metric_data
    scale = length_scale(b)
    lev = o.clip((basis * basis).sum(1) * len(x) / 3, 0.05, 4.0)
    leverage = lev[:, None] + columns(o, lev, j, s, cfg.deterministic)
    wl = (0.3 + o.xp.sigmoid(local)) / (1 + (d / scale) ** 2)
    wg = (0.2 + o.xp.sigmoid(glob)) * (0.04 + 0.04 * leverage)
    if b["task"] == "R1":
        gap = o.xp.abs(j - o.ids(len(x))[:, None])
        wl = wl + 1.25 * o.float(gap <= 4)
    wt = (wl + wg + 1.5 * o.float(bond)) * o.float(mask)
    degree = _reaction(o, b, s, wt) + 0.1
    solve = _precondition(o, b, s, degree, wt, basis, cfg)
    minimum = cutoff(o, b, j) * o.float(mask)
    if b["task"] == "D":
        minimum = minimum * 0
    if cfg.use_chirality and b["task"] != "D":
        x = orient(o, x, b["stars"], chi, b["star_valid"], scale)
    # Soften both sides of each length residual. This preserves its zero
    # at the requested length and bounds the derivative near coincident sites.
    eps2 = (0.4 * scale) ** 2
    distance = o.xp.sqrt(d * d + eps2)
    boundary = o.xp.sqrt(minimum * minimum + eps2)
    prev = x
    for alpha, beta in chebyshev(cfg.iterations):
        if o.device == "cuda" and s.layout.dense:
            from .cuda_dense import Radial

            g = Radial.apply(x, wt, distance, boundary, eps2)
        else:
            diff = x[:, None] - _cols(o, x, s, cfg)
            r = norm(o, diff, eps2)
            radial = wt * (r - distance) - 1.75 * repulsive(o, r, boundary)
            g = force_sum(o, b, s, (radial / r)[..., None] * diff)
        if cfg.use_chirality and b["task"] != "D":
            # Limit leverage of long, nearly coplanar stars with a smooth
            # trust region on the volume gradient, before the metric solve.
            rot = scale * torque(o, x, b["stars"], chi, b["star_valid"], scale, cfg.deterministic)
            limited = rot * o.xp.rsqrt(1 + (rot * rot).sum(-1)[:, None])
            g = g + 0.25 * scale * centered(limited)
        y = x - alpha * solve(g) + beta * (x - prev)
        prev, x = x, centered(y)
    # A final soft local push. A zero minimum makes this identically zero
    # for every bonded pair, regardless of its measured length.
    diff = x[:, None] - _cols(o, x, s, cfg)
    r = norm(o, diff, (0.15 * scale) ** 2)
    clash = repulsive(o, r, o.xp.sqrt(minimum * minimum + (0.15 * scale) ** 2))
    div = 1 + _reaction(o, b, s, o.float(clash > 0))
    push = force_sum(o, b, s, (clash / r)[..., None] * diff)
    return centered(x + 0.8 * push / div[:, None])


def decode_geometry(o, b, h, pos, s, w, cfg):
    metric_data = metric(o, b, h, s, w, cfg)
    pooled = (
        o.collect(rms(o, h[sl]).mean(1) for sl in chunks(len(h), cfg.chunk))
        if o.lean
        else rms(o, h).mean(1)
    )
    # The three probe translations cancel under centering. Exclude these
    # null parameters so their roundoff cannot enter the moment estimates.
    readout = pooled @ w["readout"]
    bias = w["readout_bias"]
    weights = o.softmax(readout[:, : cfg.views] + bias[: cfg.views])
    # Normalize each centered view before mixing. Almost opposite views can
    # cancel in the mean, so a second normalization would amplify small errors.
    delta = centered(pos)
    scale = o.xp.rsqrt((delta * delta).mean(0).mean(-1) + 1e-4)
    seed = centered((weights[..., None] * delta * scale[None, :, None]).sum(1))
    probe = b["probe"] + 0.5 * seed + readout[:, cfg.views : cfg.views + 3]
    chi = o.xp.tanh(readout[:, -1] + bias[-1])
    start, basis = spectral(
        o, metric_data[1], probe, s, cfg, b["modes"] if b["task"] == "D" else None
    )
    x = refine(o, b, start, basis, metric_data, chi, s, cfg)
    if b["task"] == "D":
        # Fix the global dilation by least squares on observed slots. No
        # target distances or coordinates enter this projection.
        measured = norm(o, x[:, None] - _cols(o, x, s, cfg))
        use = o.float(metric_data[4])
        factor = (use * measured * metric_data[1]).sum() / ((use * measured**2).sum() + 1e-8)
        x = x * factor
    return dict(
        X=x, initial=start, d=metric_data[1], index=metric_data[0], mask=metric_data[4], chi=chi
    )
