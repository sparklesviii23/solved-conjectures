# (c) 2026 Vlad-Andrei Pomirleanu
"""Screw holonomy on ladder paths and decorated chords on open boundary faces."""

from dataclasses import dataclass
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import cdist
from .priors import TWIST, PITCH, screw


@dataclass(frozen=True)
class Seam:
    strand: tuple
    opposite: tuple
    ends: tuple
    gap: int


@dataclass(frozen=True)
class Lamination:
    seams: tuple
    cylinders: tuple
    edges: tuple
    lengths: np.ndarray
    decoration: np.ndarray


def step(count=1):
    """Homogeneous left action of a positive screw step."""
    theta = count * TWIST
    c, s = np.cos(theta), np.sin(theta)
    return np.array(
        [[c, -s, 0.0, 0.0], [s, c, 0.0, 0.0], [0.0, 0.0, 1.0, count * PITCH], [0.0, 0.0, 0.0, 1.0]]
    )


def junctions(g, max_gap=1, min_short=2, min_long=3, bulges=False):
    n = len(g.body)
    minimum = min_short if n <= 75 else min_long
    exits = {}
    entries = {}
    for k, row in enumerate(g.stacks):
        if len(row) < minimum:
            continue
        a, b = row[0]
        u, v = row[-1]
        entries[int(a)] = (k, 0, int(b))
        exits[int(b)] = (k, 0, int(a))
        entries[int(v)] = (k, 1, int(u))
        exits[int(u)] = (k, 1, int(v))
    candidates = []
    outer = next((f for f,row in enumerate(g.boundary) if n in row),-1)
    for i in range(n):
        if i not in exits:
            continue
        a,side,u = exits[i]
        for gap in range(1, max_gap + 1):
            j = i + gap
            if j not in entries:
                continue
            b, end, v = entries[j]
            if a == b or abs(u - v) < 12 or (g.body[i + 1 : j] >= 0).any():
                continue
            if g.face[u] != g.face[j]:
                continue
            face = g.face[j]
            # Both termini must enter the same open junction boundary.
            asymmetric = bulges and g.degree[face] == 2 and g.branch[face]
            if g.degree[face] < 3 and face!=outer and not asymmetric:
                continue
            candidates.append(Seam((i, j), tuple(sorted((u, v))), ((a, side), (b, end)), gap))
    if not candidates:
        return []
    # The input order already resolves ties by strand. The gap bound is two.
    answer = []
    for gap in range(1,max_gap+1):
        lengths = {}
        for seam in candidates:
            if seam.gap==gap:
                extent = sum(len(g.stacks[k]) for k,_ in seam.ends)
                lengths.setdefault(extent,[]).append(seam)
        for k in range(max(lengths,default=0),0,-1):
            if k in lengths:
                answer.extend(lengths[k])
    return answer


def weld(stacks, candidates):
    """Match open ends. Each acyclic component is a path with two free ends."""
    links = {}
    opposite = {(k,t):(k,1-t) for k in range(len(stacks)) for t in (0,1)}
    kept = []
    for seam in candidates:
        a, b = seam.ends
        if a in links or b in links or opposite[a]==b:
            continue
        left,right = opposite[a],opposite[b]
        opposite[left],opposite[right] = right,left
        links[a] = b
        links[b] = a
        kept.append(seam)
    seen = set()
    bodies = []
    for k in range(len(stacks)):
        if k in seen or ((k, 0) in links and (k, 1) in links):
            continue
        start = (k, int((k, 0) in links))
        path = []
        while start is not None:
            idx, end = start
            if idx in seen:
                raise ValueError("Cyclic weld")
            seen.add(idx)
            row = stacks[idx]
            path.append(row[::-1, ::-1] if end else row)
            start = links.get((idx, 1 - end))
        bodies.append(np.concatenate(path))
    if len(seen) != len(stacks):
        raise ValueError("Unassigned ladder")
    return tuple(kept), tuple(bodies)


def maximal(sites, arc, symbols, weights):
    """Maximum-weight planar matching between distinct boundary arcs."""
    m = len(sites)
    if m < 2:
        return ()
    x = np.asarray(sites, dtype=int)
    gain = weights[symbols[x][:, None], symbols[x][None, :]].copy()
    gain[(np.abs(x[:, None] - x[None, :]) < 4) | (arc[x][:, None] == arc[x][None, :])] = 0.0
    dp = np.zeros((m + 1, m + 1))
    take = np.full((m, m + 1), -1, int)
    for j in range(1, m + 1):
        dp[:j, j] = dp[:j, j - 1]
        for k in np.flatnonzero(gain[: j - 1, j - 1]):
            alt = dp[: k + 1, k] + dp[k + 1, j - 1] + gain[k, j - 1]
            changed = alt > dp[: k + 1, j]
            dp[: k + 1, j][changed] = alt[changed]
            take[: k + 1, j][changed] = k
    indices = [(0, m)]
    chords = []
    while indices:
        i, j = indices.pop()
        if i >= j:
            continue
        k = take[i, j]
        if k < 0:
            indices.append((i, j - 1))
        else:
            chords.append(tuple(sorted((int(x[k]), int(x[j - 1])))))
            indices.extend(((i, k), (k + 1, j - 1)))
    return tuple(chords)


def decorate(g, symbols, weight=4.2, shear=0.42):
    """Ideal boundary in a half-plane chart. Each end has one horocycle."""
    if not 3.6 <= weight <= 4.8:
        raise ValueError("Lamination weight")
    n = len(symbols)
    w = np.array([[0, 0, shear, 1], [0, 0, 2, 0], [shear, 2, 0, 0.62], [1, 0, 0.62, 0.0]])
    edges = []
    lengths = []
    marks = np.zeros((n, 2))
    for f, row in enumerate(g.boundary):
        if g.degree[f] < 3 and not (n in row and g.degree[f] >= 2):
            continue
        sites = [u for u in row if u < n and g.body[u] < 0]
        if len(sites) < 2:
            continue
        # A monotone projective boundary coordinate in this face chart.
        abscissa = {v: np.tan(np.pi * ((j + 0.5) / len(row) - 0.5)) for j, v in enumerate(row)}
        for i, j in maximal(sites, g.arc, symbols, w):
            a, b = abscissa[i], abscissa[j]
            diameter = abs(a - b) * np.exp(-0.5 * weight)
            marks[i] = a, diameter
            marks[j] = b, diameter
            length = 2 * np.log(abs(a - b) / np.sqrt(marks[i, 1] * marks[j, 1]))
            lengths.append(length)
            edges.append((i, j))
    return tuple(edges), np.asarray(lengths), marks


def seam_candidates(g, cfg):
    short = len(g.body) <= 85
    gap = cfg.bridge if short else cfg.medium_bridge
    bulges = cfg.bulges if short else cfg.medium_bulges
    return junctions(g, gap, cfg.short_stack, cfg.long_stack, bulges) if cfg.coaxial else ()


def augment(part, g, x, cfg):
    """Complete a planar scaffold with supported pairs at two free stem ends."""
    from dataclasses import replace
    from .partition import WEIGHTS, inside
    from .ribbon import decompose
    setting = cfg.short_completion if len(x) <= 85 else cfg.medium_completion
    if not cfg.coaxial or not setting or len(x) > 512:
        return part, g, None
    wobble, stack, bound = setting[:3]
    mean = setting[3] if len(setting)>3 else 0.
    w = WEIGHTS.copy()
    w[2,3] = w[3,2] = wobble
    other = decompose(inside(x,w,stack=stack).mates)
    original, _ = weld(g.stacks,seam_candidates(g,cfg))
    selected = [z.opposite for z in original]
    preferred = None
    for z in junctions(other,2,2,2,True):
        if z.opposite in selected:
            continue
        rungs = []
        for body,end in z.ends:
            row = other.stacks[body]
            rungs.extend(row[-2:] if end else row[:2])
        i,j = np.array(rungs,dtype=np.int32).T
        mass = part.entries(i,j)
        if np.min(mass)<bound or np.mean(mass)<mean:
            continue
        mates = part.mates.copy()
        if np.any((mates[i]>=0)&(mates[i]!=j)) or np.any((mates[j]>=0)&(mates[j]!=i)):
            continue
        mates[i],mates[j] = j,i
        trial = decompose(mates)
        if trial.genus:
            continue
        by_pair = {edge.opposite:edge for edge in junctions(trial,2,2,2,True)}
        target = selected + [z.opposite]
        if not all(p in by_pair for p in target):
            continue
        seams,_ = weld(trial.stacks,[by_pair[p] for p in target])
        if [edge.opposite for edge in seams]!=target:
            continue
        # The posterior and partition function still describe the primary ensemble.
        part = replace(part,mates=mates)
        g,preferred,selected = trial,seams,target
    return part,g,preferred


def decorate_and_weld(g, x, cfg, preferred=None):
    choices = seam_candidates(g,cfg) if preferred is None else preferred
    seams, cylinders = weld(g.stacks, choices)
    edges, h, dec = decorate(g, x, cfg.lam_weight, cfg.shear)
    if not cfg.lamination:
        edges, h, dec = (), np.empty(0), np.zeros_like(dec)
    return Lamination(seams, cylinders, edges, h, dec)


def metric_graph(n, part, geometry):
    a = np.diag(np.ones(n - 1), 1)
    if len(part.pairs):
        i, j = part.pairs.T
        a[i, j] = 2.4
    for (i, j), d in zip(geometry.edges, geometry.lengths, strict=True):
        a[i, j] = d / 5.9
    for s in geometry.seams:
        i, j = s.opposite
        a[i, j] = 1.0
    return shortest_path(csr_matrix(a + a.T), method="D", directed=False)


def apply_metric(d, stiffness, geom, shape=()):
    for row in geom.cylinders:
        ix = row.ravel()
        ideal = screw(len(row),shape).reshape(-1, 3)
        mask = np.ix_(ix, ix)
        d[mask] = cdist(ideal, ideal)
    for seam in geom.seams:
        i, j = seam.opposite
        stiffness[i, j] = stiffness[j, i] = 0.85
    return d, stiffness
