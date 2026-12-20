# (c) 2026 Vlad-Andrei Pomirleanu
"""One metric head, a frame connection and a batched four-sheet integrator."""

from omega.geometry import chebyshev
from .tiles import allsum, scalar_rows, square, tile
from .algebra import cols, transpose
from .connection import cartan, center, spectral, torque, orient, poisson
from .junction import gather_pairs
from .observations import SCALE, preprocess
from .trunk import initialize, count, pair_fields, trunk


def prior_metric(o, b, s, slots):
    n = len(b["raw"])
    xp = o.xp
    task = b["task"]
    path = b["path"]
    idx = o.ids(n)[:, None]
    j = o.ids(n)[None, :] if n <= 512 else o.clip(b["candidates"], 0, n - 1)
    bond = b["bond"]
    gap = o.float(xp.abs(idx - j))
    if task == "D":
        z = b["modes"].reshape(n, -1)
        if n <= 512:
            q = (z * z).sum(1)
            second = (q[:, None] + q[None, :] - 2 * z @ z.T) * 0.25
        else:
            second = ((z[:, None] - z[j]) ** 2).sum(-1) * 0.25
        prior = 2.5 * xp.sqrt(10.0 * o.clip(second - 0.18, 1e-5, 1e6))
        bond = bond * 0
    else:
        local = b["cov"][:, None] + b["cov"][j]
        if task == "R2":
            prior = local + 0.84 * (path - 1)
        elif task == "R1":
            u = gap - 1.0
            arc = 6 * gap * xp.rsqrt(1.0 + 0.12 * u + (u / 6.0) ** 2)
            remote = 10.0 * xp.sqrt(path + 1.0)
            prior = arc + o.clip((gap - 4.0) / 12.0, 0.0, 0.65) * (remote - arc)
        else:
            # The path-conditioned metric has a sublinear growth law.
            prior = b["continuum"]
        prior = xp.where(bond > 0, local, prior)
    prior = prior * o.float(idx != j)
    if n <= 64:
        return prior, prior, bond, gap
    return (prior, *(gather_pairs(o, x, slots) for x in (prior, bond, gap)))


def phase_energy(o, r, p, short, long, length):
    if o.device == "cuda":
        from .dense import Energy

        return Energy.apply(r, p, short, long, length)
    xp = o.xp

    def rho(x):
        return xp.sqrt(x * x + 0.0225) - 0.15

    a = xp.log(p) - rho((r - short) / (0.45 * length))
    b = xp.log1p(-p) - rho((r - long) / length)
    t = xp.maximum(a, b)
    return -t - xp.log(xp.exp(a - t) + xp.exp(b - t))


def stress_projection(o, x, observed, live, steps=12):
    """Complete observation-metric majorization on four simultaneous sheets."""
    n = len(x)
    y = tile(o, x).swapaxes(0, 1)
    u = tile(o, live)
    active = u[:, None] * u[None, :]
    d = (square(o, observed) * active)[None, :, :]

    def distance(q):
        return o.xp.sqrt(((q[:, :, None, :] - q[:, None, :, :]) ** 2).sum(-1) + 1.0e-6)

    count = u.sum()
    for _ in range(steps):
        b = d / distance(y)
        y = ((b.sum(-1, keepdims=True) * y - b @ y) / count) * u[None, :, None]
    r = distance(y)
    factor = (r * d).sum(-1).sum(-1) / ((r * r * active[None]).sum(-1).sum(-1) + 1.0e-8)
    return (y * factor[:, None, None]).swapaxes(0, 1)[:n]


def refinement(
    o, b, s, seed, basis, target, d0, d1, p, local, glob, mask, bond, training, observed
):
    xp = o.xp
    scale = SCALE[b["task"]]
    live = o.float(b["live"])
    n = len(seed)
    leverage = (basis * basis).sum(-1)
    leverage = leverage[:, None] + cols(o, leverage, s)
    wl = (0.3 + xp.sigmoid(local)) / (1.0 + (d0 / scale) ** 2)
    if b["task"] == "R1":
        wl = wl + 1.25 * o.float(xp.abs(s.nbr - o.ids(n)[:, None]) <= 4)
    wg = (0.2 + xp.sigmoid(glob)) * (0.04 + 0.04 * leverage)
    wt = (wl + wg + 1.5 * bond) * mask
    rigid = b["task"] in ("R1", "R2")
    cutoff = (
        (0.72 if rigid else 0.65) * (b["radii"][:, None] + b["radii"][s.nbr]) * (1.0 - bond) * mask
    )
    if b["task"] == "D":
        cutoff = cutoff * 0.0
    # Sheet shifts implement four fixed offsets of the posterior log odds.
    odds = o.constant((0.2, 1.0, 4.0, 16.0), o.fp)
    blend = (p[..., None] * odds) / (1.0 - p[..., None] + p[..., None] * odds)
    blend = blend * (1.0 - bond[..., None]) * mask[..., None]
    if b["task"] == "D":
        blend = blend * 0.0
    wells = d0[..., None] + blend * (d1 - d0)[..., None]
    eps = ((0.40 if rigid else 1.25) * scale) ** 2
    distance = xp.sqrt(wells * wells + eps)
    minimum = xp.sqrt(cutoff * cutoff + eps)
    degree = (
        0.12
        + scalar_rows(o, wt * (0.8 + 0.15 * d0 / scale))
        + (0.035 if rigid else 0.12) * scalar_rows(o, mask * (1.0 - bond))
    )
    x = xp.broadcast_to(seed[:, None, :], (n, 4, 3))
    previous = x

    def differences(y):
        if n <= 64:
            a = tile(o, y)
            return (a[:, None] - a[None])[:n, :n]
        return y[:, None] - cols(o, y, s)

    for alpha, beta in chebyshev(3):
        if o.device == "cuda" and n <= 64:
            from .dense import Force

            g = Force.apply(
                tile(o, x), square(o, wt), square(o, distance), square(o, minimum), eps, 0.3 * scale
            )[:n]
        else:
            diff = differences(x)
            norm = xp.sqrt((diff * diff).sum(-1) + eps)
            repulse = o.clip(minimum[..., None] - norm, 0.0, 1e6)
            repulse = repulse * repulse / (repulse + 0.3 * scale)
            radial = (wt[..., None] * (norm - distance) - repulse) / norm
            g = scalar_rows(o, radial[..., None] * diff)
        if b["task"] != "D":
            g = g + 0.25 * torque(o, b, x, target, scale)
        y = (
            x
            - (0.91 if rigid else 0.42) * alpha * (g / degree[:, None, None])
            + (0.85 if rigid else 0.6) * beta * (x - previous)
        )
        previous, x = x, center(o, y, live)
    diff = differences(x)
    eps = ((0.22 if rigid else 1.0) * scale) ** 2
    norm = xp.sqrt((diff * diff).sum(-1) + eps)
    clash = o.clip(xp.sqrt(cutoff * cutoff + eps)[..., None] - norm, 0.0, 1e6)
    active = clash**2 / (clash**2 + ((0.13 if rigid else 0.3) * scale) ** 2)
    push = scalar_rows(o, (active * clash / norm)[..., None] * diff)
    x = center(
        o, x + (0.72 if rigid else 0.32) * push / (1.0 + scalar_rows(o, active))[..., None], live
    )
    if b["task"] == "D" and n <= 512:
        x = stress_projection(o, x, observed, live)
    measure = xp.sqrt((differences(x) ** 2).sum(-1) + 1e-6)
    if b["task"] == "D" and n > 512:
        use = mask[..., None]
        factor = (measure * (mask * d0)[..., None]).sum(1).sum(0) / (
            (measure * measure * use).sum(1).sum(0) + 1e-8
        )
        x = x * factor[None, :, None]
        measure = measure * factor[None, None, :]
    free = phase_energy(o, measure, p[..., None], d1[..., None], d0[..., None], scale)
    stress = (measure - d0[..., None]) / scale
    energy = tile(
        o,
        scalar_rows(
            o, wt[..., None] * (free + 0.05 * stress * stress) + 0.75 * (clash / scale) ** 2
        ),
    ).sum(0) / (allsum(o, wt) + 1e-6)
    if training:
        mix = o.softmax(-4.0 * energy)
    else:
        # The first sheet wins an exact tie.
        best = -o.max(xp.where(energy == -o.max(-energy), -o.ids(4), -4))
        mix = o.float(o.ids(4) == best)
    sheets = x.swapaxes(0, 1)
    return (mix[:, None, None] * sheets).sum(0), energy


def forward(
    o, w, b, prior, training=False, explicit=False, promotion=True, rescue=True, cartan_on=True
):
    xp = o.xp
    s, slots, context, read, mass, trop, u, sketch, defect = trunk(
        o, w, b, explicit, promotion, rescue
    )
    if explicit and len(read) <= 64:
        from .junction import initial

        s = initial(o, b)
    live = o.float(b["live"])
    mask = o.float(s.valid & (s.nbr != o.ids(len(live))[:, None]))
    base, prior_d, bond, gap = prior_metric(o, b, s, slots)
    task = b["task"]
    mode = w["mode"][("A", "D", "R1", "R2").index(task)]
    v = 0.5 * (read + transpose(o, read, s))
    amp = xp.where(gap <= 4 if task == "R1" else bond > 0.5, 0.18, 0.88)
    band = o.float(gap > 8)
    a = amp * xp.tanh(v[..., 0] + mode[0] + band * mode[1])
    d0 = prior_d * (xp.sqrt(1.0 + a * a) + a) * mask
    d1 = 3.0001 + 4.9998 * xp.sigmoid(v[..., 10] + mode[2])
    gain = xp.log1p(mass * live.sum())
    score = (
        prior + v[..., 11] + 0.5 * v[..., 12] + mode[3] + gain + 0.4 * xp.tanh((8.0 - trop) * 0.2)
    )
    p = 0.00001 + 0.99998 * xp.sigmoid(score)
    # The continuum is fixed on local constraints and on the ten-dimensional projection.
    p = 0.00001 + (p - 0.00001) * o.float(gap >= 12) * mask
    if task == "D":
        p = p * 0.0 + 0.00001
    target = xp.tanh(context[:, 3:5])
    x_c, frames = cartan(o, b, s, read, mask, d0)
    probe = b["probe"] + 0.2 * context[:, :3] + 0.15 * b["tree"][:, :, 0]
    x_k, basis = spectral(o, b, s, d0, base, probe)
    if task != "D":
        x_k = orient(o, b, x_k, target, SCALE[task])

    def size(z):
        return xp.sqrt(allsum(o, z * z) / live.sum() + 0.001)

    x_c = center(o, x_c, live)
    alpha = xp.sigmoid(context[:, 5:6] + mode[4] - 2.5)
    if task == "D" or not cartan_on:
        alpha = alpha * 0.0
    seed = center(o, (1.0 - alpha) * x_k + alpha * x_c * (size(x_k) / size(x_c)), live)
    x, e = refinement(
        o, b, s, seed, basis, target, d0, d1, p, v[..., 1], v[..., 2], mask, bond, training, base
    )
    return dict(
        X=x,
        seed=seed,
        sketch=sketch,
        defect=defect,
        frames=frames,
        E=e,
        capacity=u,
        chi=target,
        P=p * mask,
        d0=d0,
        d1=d1 * mask,
        scores=mass * mask,
        tropical=trop * mask,
        mask=mask,
        bond=bond * mask,
        index=o.cast(s.nbr, o.i32),
    )
