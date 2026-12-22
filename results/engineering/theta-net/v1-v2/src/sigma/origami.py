# (c) 2026 Vlad-Andrei Pomirleanu
"""Four simultaneous Euclidean sheets with rigid hinge coordinates."""

from omega.ops import cross, norm
from omega.linalg import tridiagonal


def woodbury(o, wood, rhs):
    base, z, c, diag, off = wood
    v = rhs.swapaxes(0, 1).reshape(len(diag), -1)
    y = base @ v if len(base) else tridiagonal(o, diag, off, v)
    return (y - z @ (c @ v)).reshape(len(diag), rhs.shape[0], 3).swapaxes(0, 1)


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


def hinge(o, body, x, regular, drive, load):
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
    delta = turn + owner.T @ shift
    loose = regular + drive + 0.16 * turn
    return x + o.xp.where(rigid[None, :, None] > 0.5, delta, loose)


def laplace_action(weights, x):
    return weights.sum(-1, keepdims=True) * x - weights @ x


def ranks(o, b, prob, enabled):
    """Maximum-score disjoint extraction without a device-to-host selection."""
    n = len(prob)
    ids = o.ids(n)
    if not enabled:
        return o.zeros((n, n))
    allowed = b["active"] & (ids[None, :] > ids[:, None])
    # The posterior already includes the face, cut and transport covariates.
    # Reapplying them here would double-count the structural evidence.
    base = o.stop(prob)
    chosen = o.zeros((n, n))
    for k in range(3):
        at = o.xp.argmax(o.xp.where(allowed, base, -1.0e8).reshape(-1))
        used = (ids == at // n) | (ids == at % n)
        live = (ids[:, None] * n + ids[None, :] == at) & allowed
        chosen = chosen + (k + 1) * o.float(live | live.T)
        allowed = allowed & (~used[:, None]) & (~used[None, :])
    return chosen


def energy(o, b, x, active, p, d0, d1, nonbond, prior):
    d = distances(o, x)

    def half(v):
        return 0.5 * v.sum(-1).sum(-1)

    clash = half(o.float(nonbond) * o.clip(3.6 - d, 0.0, 10.0) ** 2)
    strain = half((0.55 * o.float(b["bond"]) + 0.22 * b["local"]) * (d - d0) ** 2)
    pair = phase_energy(o, d, p, d1, d0)
    far = half(0.10 * pair * o.float(b["eligible"])) / len(p)
    evidence = o.clip(o.xp.log(p) - o.xp.log1p(-p) - prior, -2.0, 3.0)
    binding = half(active * (0.62 * (d - d1) ** 2 - 3.3 - 0.85 * evidence))
    return 0.35 * strain + 1.6 * clash + far + binding


def contact_map(o, wood, order, short):
    """Minimum-strain extension from three differences to all vertices."""
    idx = o.ids(len(order))
    fixed = o.ids(3) + 1
    upper = idx[:, None] < idx[None, :]
    incidence = o.float((order[..., None] == fixed) & upper[..., None])
    v = incidence.sum(1) - incidence.sum(0)
    lengths = (short[..., None] * incidence).sum(0).sum(0)
    mask = o.float(o.ids(4)[:, None] >= fixed[None, :])
    a = v[None] * mask[:, None, :]
    z = woodbury(o, wood, a)
    schur = a.swapaxes(1, 2) @ z
    # Positive diagonal compliance regularizes absent columns and the active set.
    h = schur + (0.042 + 1.0 - o.clip((a * a).sum(1), 0.0, 1.0))[:, :, None] * o.eye(3)
    r, s, t = h[:, 0], h[:, 1], h[:, 2]
    inv = o.stack((cross(o, s, t), cross(o, t, r), cross(o, r, s)), 2)
    inv = inv / (r * cross(o, s, t)).sum(1)[:, None, None]
    return a, z @ inv, lengths


def collapse(o, b, initial, p, d0, d1, confidence, prior, training=False, steps=9, forced=None):
    """Apply the first m constraints on sheet m. No cross-sheet edges occur."""
    n = len(initial)
    xp = o.xp
    order = ranks(o, b, p, b["cavity"]) if forced is None else forced
    active = o.float((order[None] > 0) & (order[None] <= o.ids(4)[:, None, None]))
    cols, extension, lengths = contact_map(o, b["wood"], order, d1)
    load = o.clip(xp.abs(extension).sum(-1), 0.0, 1.0)
    x = xp.broadcast_to(initial[None], (4, n, 3))
    nonbond = (~b["bond"]) & (o.ids(n)[:, None] != o.ids(n)[None, :])
    for _ in range(steps):
        d = distances(o, x, 1.0e-4)
        scale = (
            attenuate(o, d, d0, b["eligible"], b["exposure"], b["active"]) if b["cavity"] else 1.0
        )
        weights = long_spring(
            o, d, d0, scale, b["bond"], b["local"], 0.048 * confidence / n, nonbond
        )
        residual = laplace_action(weights, x)
        regular = woodbury(o, b["wood"], residual)
        lever = cols.swapaxes(1, 2) @ x
        demand = (lengths[None] / norm(o, lever, 1.0e-4) - 1.0)[..., None] * lever
        drive = 0.62 * (extension @ demand)
        x = hinge(o, b["body"], x, regular, drive, load)
        x = x - x.mean(1, keepdims=True)
    value = energy(o, b, x, active, p, d0, d1, nonbond, prior)
    if training:
        mix = o.softmax(-value / 0.5, 0)
    else:
        mix = o.float(o.ids(4) == xp.argmin(value))
    return (mix[:, None, None] * x).sum(0), value, x, order
