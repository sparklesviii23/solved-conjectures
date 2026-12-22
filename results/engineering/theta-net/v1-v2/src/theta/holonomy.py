# (c) 2026 Vlad-Andrei Pomirleanu
"""Complete inter-element grammar and antiparallel screw offsets."""

from dataclasses import dataclass
import numpy as np
from .ensemble import transport, AFFINITY
from .ribbon import decompose, boundary_basis
from .partition import inside
from .teichmuller import augment, decorate_and_weld


@dataclass
class Proposal:
    symbols: np.ndarray
    part: object
    graph: object
    geometry: object
    cut: object
    kind: np.ndarray
    mass: np.ndarray
    factors: tuple
    separation: np.ndarray
    raw: np.ndarray
    duplex: np.ndarray
    shifted: np.ndarray
    weld: np.ndarray
    motif: np.ndarray
    prior: np.ndarray
    score: np.ndarray
    active: np.ndarray
    selected: np.ndarray


def sectors(graph, cut):
    body = graph.body
    f = graph.face
    n = len(f)
    i, j = np.ogrid[:n, :n]
    free = body < 0
    ends = np.zeros(n, bool)
    for row in graph.stacks:
        ends[row[[0, -1]].ravel()] = True
    loop = free[:, None] & free[None, :]
    groove = free[:, None] ^ free[None, :]
    junction = ends[:, None] & ends[None, :] & (cut <= 2)
    mask = (np.abs(i - j) >= 12) & (
        free[:, None] | free[None, :] | (body[:, None] != body[None, :])
    )
    return np.where(
        mask, np.where(loop, 4, np.where(groove, 3, np.where(junction, 1, 2))), 0
    ).astype(np.int32)


def shift2(z, a, b):
    """Nonperiodic shift on a sheet. The sign is the displacement of the source."""
    n = len(z)
    out = np.zeros_like(z)
    if abs(a) < n and abs(b) < n:
        out[max(a, 0) : n + min(a, 0), max(b, 0) : n + min(b, 0)] = z[
            max(-a, 0) : n - max(a, 0), max(-b, 0) : n - max(b, 0)
        ]
    return out


SECTORS = (0.45, 0.08, 0.2, 0.04)
PRIOR = (1.40, 0.72, 0.36, -0.85, -0.32)
OFFSETS = ((-1, -4), (-1, -5), (-1, -6), (-2, -4), (-2, -5), (-2, -6))


def screw_field(h, weights):
    result = np.zeros_like(h)
    for (a, b), c in zip(OFFSETS, weights, strict=True):
        result += c * shift2(h, a, b)
    return (result + result.T) * (0.5 / sum(weights))


def handles(x, a):
    g = AFFINITY[x[:, None], x[None, :]] * a[:, None] * a[None, :]
    i, j = np.ogrid[: len(x), : len(x)]
    g[np.abs(i - j) < 4] = 0.0
    h = g + shift2(g, -1, 1) + shift2(g, 1, -1)
    # A duplex candidate requires a supported second rung and both partners.
    canonical = (x[:, None] + x[None, :] == 3) | (x[:, None] + x[None, :] == 5)
    rung = (g > 0.12) & canonical
    center = rung & ((h - g) > 0.38) & (h > 1.0)
    duplex = rung & (center | shift2(center, -1, 1) | shift2(center, 1, -1))
    # Competing centers cannot share a duplex valence. Reserve complete
    # supported runs in descending local affinity, independently of the 3D labels.
    i, j = np.where(np.triu(center, 12))
    chosen = np.zeros_like(center)
    used = np.zeros(len(x), bool)
    for k in np.argsort(-h[i, j], kind="stable"):
        u, v = i[k], j[k]
        if used[u] or used[v] or h[u, v] < 2.1:
            continue
        row = [
            (p, q)
            for p, q in ((u - 1, v + 1), (u, v), (u + 1, v - 1))
            if 0 <= p and q < len(x) and q - p >= 12 and duplex[p, q] and not (used[p] or used[q])
        ]
        if len(row) < 2:
            continue
        for p, q in row:
            chosen[p, q] = chosen[q, p] = True
            used[p] = used[q] = True
    return h, chosen


def receptors(x, graph):
    n = len(x)
    a = x == 0
    gnra = (x[:-3] == 2) & ((x[2:-1] == 0) | (x[2:-1] == 2)) & a[3:]
    q = a.astype(float)
    for h in range(4):
        q[h : n - 3 + h] += 0.5 * gnra
    q *= graph.body < 0
    z = q[:, None] * (graph.body[None, :] >= 0)
    return z + z.T


def propose(symbols, cfg):
    x = np.asarray(symbols, dtype=np.int32)
    setting = cfg.short_partition if len(x)<=85 else cfg.medium_partition
    if setting and len(x)<=512:
        from .partition import WEIGHTS
        wc,gc,wobble,init,stack=setting
        weights=WEIGHTS.copy()
        weights[0,3]=weights[3,0]=wc
        weights[1,2]=weights[2,1]=gc
        weights[2,3]=weights[3,2]=wobble
        part=inside(x,weights,init,stack)
    else:
        part = inside(x)
    g = decompose(part.mates)
    part,g,preferred = augment(part,g,x,cfg)
    cut = boundary_basis(part, g)
    geometry = decorate_and_weld(g, x, cfg, preferred)
    l, r, mass = transport(x, part.open)
    dist = cut.distance[g.face[:, None], g.face[None, :]]
    separation = dist / (1.0 + len(part.pairs))
    kind = sectors(g, dist)
    h, duplex = handles(x, part.open)
    field = screw_field(h, cfg.kernel) / AFFINITY.max() if cfg.shift else np.zeros_like(h)
    seam = np.zeros_like(h)
    for edge in geometry.seams:
        i, j = edge.opposite
        seam[i, j] = seam[j, i] = 1.0
    motif = receptors(x, g)
    # The same bounded log prior acts on every observed order.
    bonus = np.array([0.0, *SECTORS])[kind]
    a, b, c, d, e = PRIOR
    prior = bonus + a * seam + b * field + c * motif + d * np.sqrt(separation) + e
    score = (kind > 0) * np.exp(np.clip(prior, -3, 3))
    # Short candidates at supported duplex centers have separate long-range targets.
    i, j = np.where(np.triu((kind > 0) & (~duplex), 1))
    order = np.lexsort((j, i, -score[i, j]))
    active = np.column_stack((i[order], j[order])).astype(np.int32)
    return Proposal(
        x,
        part,
        g,
        geometry,
        cut,
        kind,
        mass,
        (l, r),
        separation,
        h,
        duplex,
        field,
        seam,
        motif,
        prior,
        score,
        active,
        active[:3],
    )
