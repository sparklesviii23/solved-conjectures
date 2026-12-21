# (c) 2026 Vlad-Andrei Pomirleanu
"""Four simultaneous Euclidean sheets with rigid hinge coordinates."""

from omega.ops import cross, norm
from omega.linalg import tridiagonal
from .capacity import total
from .plaquette import extract, extension


def woodbury(o, wood, rhs):
    base, z, c, diag, off = wood
    v = rhs.swapaxes(0, 1).reshape(len(diag), -1)
    y = base @ v if len(base) else tridiagonal(o, diag, off, v)
    if z.shape[1]:
        y = y - z @ (c @ v)
    return y.reshape(len(diag), rhs.shape[0], rhs.shape[-1]).swapaxes(0, 1)


def distances(o, x, eps=1.0e-6):
    d = x[..., :, None, :] - x[..., None, :, :]
    return o.xp.sqrt((d * d).sum(-1) + eps)


def phase_energy(o, r, p, short, long, length=5.9):
    xp = o.xp

    def rho(x):
        return xp.sqrt(x * x + 0.0225) - 0.15

    a = xp.log(p) - rho((r - short) / (0.45 * length)) - xp.log(o.array(0.45, o.fp))
    b = xp.log1p(-p) - rho((r - long) / length)
    t = xp.maximum(a, b)
    return -t - xp.log(xp.exp(a - t) + xp.exp(b - t))


def attenuate(o, r, d0, eligible, openness, promoted):
    strength = o.clip(0.87 * openness + 0.95 * o.float(promoted), 0.0, 0.99)
    return 1.0 - strength * o.float((r < d0) & eligible)


def long_spring(o, r, d0, potential, bond, local, far, nonbond):
    # The steric constraint is independent of the attenuation.
    w = potential * far + 0.46 * o.float(bond) + 0.23 * local
    return w * (d0 / r - 1.0) + 0.58 * o.float(nonbond) * o.clip(3.6 / r - 1.0, 0.0, 1.0e4)


def hinge(o, body, x, regular, drive, load, mobile=0.):
    """Cayley update. All points on a body use the same orthogonal matrix."""
    anchor, owner, rigid = body
    center = anchor @ x
    lever = x - owner.T @ center
    radius = (lever * lever).sum(-1)
    torque = owner @ cross(o, lever, drive + 0.024 * regular)
    inertia = owner @ ((load + 0.024) * radius)[..., None]
    cayley = 0.62 * torque / (inertia + 1.0e-5)
    q = owner.T @ cayley
    turn = 2 * cross(o, q, lever + cross(o, q, lever)) / (1.0 + (q * q).sum(-1, keepdims=True))
    shift = 0.33 * (owner @ regular) / (1.0e-5 + owner.sum(1)[:, None])
    if mobile:
        shift = shift + mobile * (owner @ drive) / (1.0e-5 + (owner @ load[...,None]))
    delta = turn + owner.T @ shift
    loose = regular + drive + 0.16 * turn
    return x + o.xp.where(rigid[None, :, None] > 0.5, delta, loose)


def laplace_action(weights, x):
    delta = x[..., :, None, :] - x[..., None, :, :]
    return (weights[..., None] * delta).sum(-2)


def energy(o, b, x, active, p, d0, d1, nonbond, prior, dipoles=None):
    d = distances(o, x)

    def half(v):
        return 0.5 * v.sum(-1).sum(-1)

    clash = half(o.float(nonbond) * o.clip(3.6 - d, 0.0, 10.0) ** 2)
    strain = half((0.55 * o.float(b["bond"]) + 0.22 * b["local"]) * (d - d0) ** 2)
    pair = phase_energy(o, d, p, d1, d0)
    far = half(0.10 * pair * o.float(b["eligible"])) / len(p)
    if dipoles is None:
        evidence = o.clip(o.xp.log(p) - o.xp.log1p(-p) - prior, -2.0, 3.0)
        binding = half(active * (0.62 * (d - d1) ** 2 - b["binding"] - 0.85 * evidence))
    else:
        from .plaquette_v2 import binding as collective
        binding = collective(o, b, x, dipoles)
    return 0.35 * strain + 1.6 * clash + far + binding


def collapse(o, b, initial, p, d0, d1, confidence, prior, training=False, steps=9, field=None):
    """Apply the first m constraints on sheet m. No cross-sheet edges occur."""
    n = len(initial)
    xp = o.xp
    if field is None:
        field = xp.log(p) - xp.log1p(-p) - prior
    # The grouped intensity is fixed before a sheet can recruit a dipole.
    if "intensity" in b:
        field = b.get("neural_score",1.)*field+b["intensity"]
    from .recruit import select
    order, centers, adjusted = select(o,field,b)
    field=.65*o.clip(adjusted,-5.,5.)+.35*field
    active = o.float((order[None] > 0) & (order[None] <= o.ids(4)[:, None, None]))
    dipoles = None
    mobility = 0.
    if b.get("dipoles", True):
        from .plaquette_v2 import dense, relief
        dipoles = dense(o, b, order, d1, field)
        cols, extend, lengths = dipoles.columns, dipoles.extension, dipoles.lengths
        boundary = relief(o, b, dipoles)
        hinge_mask = xp.maximum(boundary[:,None,:],boundary[:,:,None])
        release = 1. - b.get("flank",.96)*hinge_mask*o.float((~b["bond"]) & (b["local"]==0) & (b["weld"]==0))
        mobility = b.get("mobile",.45)
    else:
        cols, extend, lengths = extension(o, b, order, centers, d1)
        release = 1.
    load = o.clip(xp.abs(extend).sum(-1), 0.0, 1.0)
    x = xp.broadcast_to(initial[None], (4, n, 3))
    nonbond = (~b["bond"]) & (o.ids(n)[:, None] != o.ids(n)[None, :])
    if b.get("barrier", 0.0) > 0.0:
        weak = 0.5 - 0.5 * xp.tanh(0.5 * b["support_slope"] * field)
        protected = o.float(b["eligible"] & (b["weld"] == 0))
        factor = b["barrier"] * weak * protected * (1.0 - active) * release
    for it in range(steps):
        d = distances(o, x, 0.16)
        scale = attenuate(o, d, d0, b["eligible"], b["exposure"], b.get("represented",b["active"]))
        weights = long_spring(
            o, d, d0, scale * release, b["bond"], b["local"], 0.048 * confidence / n, nonbond
        )
        if b.get("barrier", 0.0) > 0.0:
            # Positive, bounded excluded-volume field outside supported patches.
            a = b["clearance"] / d - 1.0
            pos = o.clip(a, 0.0, 30.0)
            penalty = pos * pos / (pos + 0.08) * factor
            row = penalty.sum(-1, keepdims=True)
            weights = weights + penalty / (1.0 + 0.5 * (row + row.swapaxes(-1, -2)))
        delta = x[:, :, None, :] - x[:, None, :, :]
        # Use a separate dyadic exponent on each sheet. A large force
        # on one chart must not alter rounding on the background chart.
        force = weights[..., None] * delta
        residual = o.stack([total(o, force[m], 1) for m in range(4)], 0)
        regular = woodbury(o, b["wood"], residual)
        lever = cols.swapaxes(1, 2) @ x
        demand = (xp.sqrt(lengths[None] ** 2 + 0.16) / norm(o, lever, 0.16) - 1.0)[
            ..., None
        ] * lever
        drive = (0.82 if dipoles is not None else 0.62) * (extend @ demand)
        # Coaxial bodies share one motion. The last two sweeps give the
        # individual stems bounded relative motion at the elastic seam.
        if b["welded"] and it < steps - 2:
            x = hinge(o, b["joined"], x, regular, drive, load, mobility)
        elif b["welded"]:
            x = hinge(o, b["body"], x, 0.30 * regular, 0.30 * drive, load, mobility)
        else:
            x = hinge(o, b["body"], x, regular, drive, load, mobility)
        x = x - x.mean(1, keepdims=True)
    if "contour" in b:
        from .contour import action
        x = action(o,b,x,dipoles)
    value = energy(o, b, x, active, p, d0, d1, nonbond, prior, dipoles)
    # Piecewise differentiation follows the unique minimizing chart.
    # An exact tie uses the first minimizer in both fitting and evaluation.
    mix = o.float(o.ids(4) == xp.argmin(o.stop(value)))
    return (mix[:, None, None] * x).sum(0), value, x, order
