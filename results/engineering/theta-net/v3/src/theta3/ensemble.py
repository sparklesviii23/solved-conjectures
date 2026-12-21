# (c) 2026 Vlad-Andrei Pomirleanu
"""Dimensionless signed transport and local thermodynamic contrasts."""

import numpy as np
from .ribbon import Array
from .capacity import scale

# Symmetric affinity in the observed A,C,G,U order.
AFFINITY = np.array(
    [[0.0, 0.0, 0.40, 1.0], [0.0, 0.0, 1.66, 0.0], [0.40, 1.66, 0.0, 0.63], [1.0, 0.0, 0.63, 0.0]]
)
PHASE = (-5, -3, -1, 0, 1, 2, 4, 6)


def transport(x, a, factors_only=False):
    """Eight asymmetric factors. Stack context runs in opposite directions."""
    z = np.eye(4)[x]
    u = a.astype(float)
    left = np.column_stack((z, np.vstack((np.zeros((1, 4)), z[:-1])) * 0.66)) + 0.018
    b = z @ AFFINITY
    right = np.column_stack((b, np.vstack((b[1:], np.zeros((1, 4)))) * 0.66)) + 0.018
    # The diagonal gauge balances column norms without changing the product.
    l, r = scale(Array(), u, left * u[:, None], right * u[:, None], cap=True)
    s = np.sqrt((np.linalg.norm(r, axis=0) + 1.0e-14) / (np.linalg.norm(l, axis=0) + 1.0e-14))
    l, r = l * s, r / s
    if factors_only:
        return l, r
    z = l @ r.T
    z = 0.5 * (z + z.T)
    if np.max(z.sum(1) - u) > 1.0e-9:
        raise ValueError("Exceeded open capacity")
    return l, r, z


def routes(v):
    row = v.cut.route
    p = v.part.pairs
    if len(p) == 0:
        return np.zeros((len(v.graph.face), 4))
    # Endpoint features project oriented dual cuts, independent of edge labels.
    width = len(p)
    route = row[v.graph.face].astype(float)
    phase = (p[:, 1] - p[:, 0]) / len(route) ** 0.5
    basis = np.column_stack(
        (
            np.ones(width),
            np.cos(phase),
            np.sin(phase),
            (v.symbols[p[:, 0]] - v.symbols[p[:, 1]]) / 3.0,
        )
    )
    return np.tanh(route @ basis / np.sqrt(1.0 + width))


def modes(v, opposite=None, sparse=None):
    """Return N by 64 by 4. The first two diagonal products differ by transport mass."""
    n = len(v.symbols)
    x = np.eye(4)[v.symbols]
    a = v.part.open[:, None].astype(float)
    if sparse is None:
        p = v.part.entries(np.arange(n)[:,None],np.arange(n)[None,:]).astype(float)
    if opposite is None:
        if sparse is not None:
            raise ValueError("Missing sparse transport")
        opposite = p @ x
    # Conditional second regime from escort probabilities. Occupancy includes
    # the unpaired state in the normalization.
    if sparse is None:
        heat = p * p
        norm = heat.sum(1, keepdims=True) + a * a + 1.0e-12
        cold = heat @ x / norm
        free = a * a / norm
    else:
        cold, free, cut = sparse
    lam = np.zeros((n, 4))
    if v.geometry.edges:
        i, j = np.array(v.geometry.edges).T
        lam[i] = x[j]
        lam[j] = x[i]
    if sparse is None:
        cut = routes(v)
    # Local antidiagonal competition, occupancy, and chord contrast.
    env = (x @ (AFFINITY / 1.66)) * a
    q = np.column_stack((x, opposite, cold, free, a, lam, cut, env))
    bank = np.empty((n, 64, 4), dtype=np.float64)
    l, r = v.factors
    bank[:, :8, 0] = 0.5 * (l + r)
    bank[:, :8, 1] = 0.5 * (l - r)
    bank[:, :8, 2:] = (
        np.stack((np.column_stack((x, opposite)), np.column_stack((cut, cold))), 2) * 0.34
    )
    carrier = np.concatenate(
        (x, opposite + 0.48 * env, cold + 0.6 * cut, np.roll(x, 1, 1) * free), axis=1
    ).reshape(n, 4, 4)
    for k, t in enumerate(PHASE):
        j = np.clip(np.arange(n) + t, 0, n - 1)
        z = q[j]
        base = z[:, :4]
        region = z[:, 4:8] + 0.65 * z[:, 8:12] + 0.25 * z[:, 14:18]
        orient = z[:, 18:22]
        gate = z[:, 12:13] - 0.5
        shift = base - 0.5 * x
        indices = slice(8 + 7 * k, 15 + 7 * k)
        rows = bank[:, indices]
        rows[:, :, 0] = np.column_stack(
            (base, gate, (env * base).sum(1), (shift * cut).sum(1) + 0.3 * z[:, 13])
        ) * (0.65 + 0.35 * np.roll(x, k % 4, 1)[:, 0:1])
        rows[:, :, 1] = rows[:, :, 0]
        rows[:, :, 2:] = np.stack(
            (
                np.column_stack(
                    (
                        region + shift * (1.0 + gate),
                        np.sum(x * region, 1),
                        np.sum(base * carrier[:, k % 4], 1),
                        np.sum(orient * shift, 1),
                    )
                ),
                np.column_stack(
                    (
                        orient + env * base + 0.7 * shift,
                        np.sum(base * region, 1),
                        np.sum(shift * opposite, 1),
                        np.sum(orient * x, 1) + gate[:, 0],
                    )
                ),
            ),
            2,
        )
    # At zero lag, direct self-pair affinity is zero. Retain the local
    # fluctuation of the opposite-side law instead of a null diagonal.
    bank[:, 34, 0:2] = a * (1.0 - a)
    bank[:, 34, 2] = np.sum(x * cold, 1) - np.sum(opposite * opposite, 1)
    bank[:, 34, 3] = np.sum(opposite * env, 1)
    bank[:, 8:] *= 0.28
    return np.ascontiguousarray(bank, np.float32)
