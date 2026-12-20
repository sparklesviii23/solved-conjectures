# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega.dyadic import reduce_sum


def total(o, x, axis):
    if o.xp is np:
        return x.sum(axis=axis, dtype=np.float64)
    from omega.pairs import _vjp1

    # Return the lattice value directly. A floating zero can erase a subnormal.
    def adjoint(g):
        shape = list(x.shape)
        shape[axis] = 1
        return o.xp.broadcast_to(g.reshape(*shape), x.shape)

    return _vjp1(o, x, lambda v: reduce_sum(o, v, axis), adjoint)


def packets(o, u, donor, acceptor):
    n = len(u)

    def shifted(x, sign):
        z = o.zeros((2, 8))
        data = o.cat([z, x * u[:, None], z], 0)
        return o.cat([data[2 + sign * t : 2 + sign * t + n] for t in range(-2, 3)])

    return shifted(donor, 1), shifted(acceptor, -1)


def action(o, a, b, c):
    return total(o, a * total(o, b * c[:, None], 0)[None, :], 1)


def scale(o, u, a, b, cap=True, dense=False):
    c = o.float(u > 0)
    a = a * c[:, None]
    b = b * c[:, None]
    if dense:
        kernel = a @ b.T
        for _ in range(4):
            r = u / (1e-8 + kernel @ c)
            c = u / (1e-8 + kernel.T @ r)
        z = r[:, None] * kernel * c[None, :]
        z = 0.5 * (z + z.T)
        if cap:
            t = o.clip(u / (z.sum(1) + 1e-8), 0.0, 1.0)
            z = t[:, None] * z * t[None, :]
        return z
    for _ in range(4):
        r = u / (1e-8 + action(o, a, b, c))
        c = u / (1e-8 + action(o, b, a, r))
    left, right = a * r[:, None], b * c[:, None]
    if cap:
        mass = marginal(o, left, right)
        t = o.clip(u / (mass + 1e-8), 0.0, 1.0)[:, None]
        left, right = left * t, right * t
    return left, right


def marginal(o, a, b):
    ones = a[:, 0] * 0 + 1
    return (action(o, a, b, ones) + action(o, b, a, ones)) * 0.5
