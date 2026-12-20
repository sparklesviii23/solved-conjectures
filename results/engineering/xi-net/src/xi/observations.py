# (c) 2026 Vlad-Andrei Pomirleanu
"""Observation-only weighted graph, tree and support construction."""

from collections import defaultdict, deque
import numpy as np
from omega.data import observed, prepare, correlated_spans, landmark_probe, _tree
from omega.config import Config

RANK = 16
FIXED = 24
EXTRA = 8
SCALE = {"A": 1.5, "D": 3.0, "R1": 6.0, "R2": 1.4}


def reliability(features, edges, unrestricted=False):
    """Count distinct parallel and antiparallel unit plaquettes."""
    links = {tuple(sorted(map(int, e))) for e in edges}
    out = {}
    for i, j in sorted(links):
        opposite = {
            (i + a, j + b)
            for a in (-1, 1)
            for b in (-1, 1)
            if i + a < j + b and len({i, j, i + a, j + b}) == 4
        }
        count = len(opposite & links)
        x, y = features[i], features[j]
        affinity = (x @ y) / (1e-5 + np.linalg.norm(x) * np.linalg.norm(y))
        signal = 0.10 + 0.14 / (1 + np.exp(-2.0 * float(affinity)))
        out[i, j] = (
            1.0 if unrestricted or j - i == 1 else 1.0 - (1.0 - signal) * np.exp(-4.0 * count)
        )
    return out


def choose(raw, count=RANK):
    """Pivoted row Gram-Schmidt. Use the first index at a tie."""
    y = np.asarray(raw, np.float64).copy()
    i = []
    for _ in range(min(count, len(raw))):
        q = (y * y).sum(1)
        q[i] = -1.0
        k = int(q.argmax())
        i.append(k)
        if q[k] > 1e-24:
            a = y[k].copy()
            y -= ((y * a).sum(1) / q[k])[:, None] * a[None, :]
    return np.asarray(i, np.int32)


def orthogonal_probe(paths, piv, features, modes, task):
    """Three independent centered contrasts, with fallback modes on a path."""
    n = len(features)
    id = np.arange(n, dtype=float)
    fallback = np.cos((id[:, None] + 0.5) * np.arange(1, 5)[None, :] * (np.pi / n))
    if task == "D":
        z = modes.reshape(n, -1).astype(float)
        z = z - z.mean(0)
        if n <= 512:
            _, v = np.linalg.eigh(z @ z.T)
            # Fix the sign of each column by its largest entry.
            a = v[:, -3:][:, ::-1]
            return (0.5 * np.sqrt(n) * a * np.sign(a[np.abs(a).argmax(0), np.arange(3)])).astype(
                "f"
            )
    g = landmark_probe(paths, piv)
    matrix = np.column_stack((g, paths, features, fallback)).astype(float)
    matrix -= matrix.mean(0)
    matrix /= np.maximum(np.sqrt((matrix**2).sum(0)), 1e-8)
    basis = []
    for j in range(3):
        q = (matrix * matrix).sum(0)
        bound = int(len(piv)) + 3
        k = j if q[j] > 0.3 else int(q[:bound].argmax())
        if q[k] < 0.1:
            k = int(q.argmax())
        v = matrix[:, k] / np.sqrt(q[k])
        basis.append(v)
        matrix -= v[:, None] * (matrix * v[:, None]).sum(0)
    return (0.5 * np.sqrt(n) * np.stack(basis, 1)).astype("f")


def support(n, required, cooperative):
    """Symmetric width-limited support and a bounded large-order proposal set."""
    adj = [{i} for i in range(n)]

    def connect(i, j):
        if len(adj[i]) < FIXED and len(adj[j]) < FIXED:
            adj[i].add(j)
            adj[j].add(i)

    for i, j in sorted(required):
        connect(i, j)
        if j not in adj[i]:
            raise ValueError("Incidence degree exceeds the static width")
    for (i, j), gamma in sorted(cooperative.items()):
        if gamma > 0.5:
            for a in (-1, 1):
                if 0 <= i + a < j - a < n:
                    connect(i + a, j - a)
    for d in range(1, FIXED // 2 + 2):
        for i in range(n - d):
            connect(i, i + d)
    idx = np.full((n, FIXED), -1, np.int32)
    for i, v in enumerate(adj):
        idx[i, : len(v)] = sorted(v)
    if n <= 512:
        return idx, None
    proposal = [set() for _ in range(n)]

    def offer(i, j):
        if abs(i - j) >= 12 and j not in adj[i] and len(proposal[i]) < 24 and len(proposal[j]) < 24:
            proposal[i].add(j)
            proposal[j].add(i)

    for i, j in sorted(required):
        if j - i >= 12:
            for a in (-2, -1, 1, 2):
                if 0 <= i + a < n:
                    offer(i + a, j)
                if 0 <= j + a < n:
                    offer(i, j + a)
    for d in (12, 13, 16, 24, 32, 48, 64, 96, 128, 256, 512, 1024, 2048):
        for i in range(n - d):
            offer(i, i + d)
    extra = np.full((n, 24), -1, np.int32)
    for i, v in enumerate(proposal):
        extra[i, : len(v)] = sorted(v)
    return idx, extra


def frames(parent, feature):
    """Rooted rigid frames from a rational local connection."""
    n = len(parent)
    ids = np.arange(n)
    v = np.stack(
        (0.17 * np.sign(ids - parent), 0.14 * feature[:, 0] - 0.08, 0.19 + 0.035 * (ids % 5)), 1
    )
    v[0] = 0
    x, y, z = v.T
    zero = x * 0
    a = np.stack((zero, -z, y, z, zero, -x, -y, x, zero), 1).reshape(n, 3, 3)
    q = (v * v).sum(-1)[:, None, None]
    r = ((1 - q) * np.eye(3) + 2 * a + 2 * v[:, :, None] * v[:, None, :]) / (1 + q)
    p = parent.copy()
    for _ in range((n - 1).bit_length()):
        if p.max() == 0:
            break
        r = r[p] @ r
        p = p[p]
    return r.astype("f")


def woodbury(chain, probe, raw):
    """Prepare a positive tridiagonal form and its fixed low-rank correction."""
    from scipy.linalg import solve_banded

    n = len(raw)
    off = -0.45 * chain.astype(np.float64)
    diag = 1.0 - np.r_[0, off] - np.r_[off, 0]
    basis = np.column_stack((probe, raw[:, :13])).astype(np.float64)
    basis -= basis.mean(0)
    u = 0.26 * basis / np.sqrt((basis * basis).sum(0, keepdims=True) + 1e-4)
    z = solve_banded((1, 1), np.array([np.r_[0, off], diag, np.r_[off, 0]]), u)
    middle = np.eye(u.shape[1]) + u.T @ z
    correction = np.linalg.solve(middle, z.T).T
    return dict(
        diag=diag.astype("f"), off=off.astype("f"), u=u.astype("f"), wood=correction.astype("f")
    )


def incidence(stars, valid, links, n, dense):
    # The second stencil records an oriented chord quartet.
    i = np.arange(n)
    h = np.minimum(i + 1, n - 1)
    distal = i.copy()
    mass = np.zeros(n, "f")
    for (a, b), g in sorted(links.items()):
        if b - a > 2 and g > mass[a]:
            distal[a] = b
            mass[a] = g
    groups = np.stack(
        (np.column_stack((i, stars)), np.stack((i, h, distal, np.maximum(distal - 1, 0)), 1)), 1
    )
    use = np.stack((valid.astype("f"), mass), 1)
    if dense:
        stencil = np.zeros((n, 2, 3, n), "f")
        for j in range(3):
            for k in range(2):
                stencil[i, k, j, groups[:, k, 0]] -= 1.0
                stencil[i, k, j, groups[:, k, 1 + j]] += 1.0
        return dict(stencil=stencil, turn=use)
    # Store only real incidences. Invalid rows cannot create a large reverse star.
    groups[use == 0] = np.broadcast_to(i[:, None, None], groups.shape)[use == 0]
    flat = groups.reshape(-1)
    order = np.argsort(flat, kind="stable")
    counts = np.bincount(flat, minlength=n)
    if counts.max() > 32:
        raise ValueError("Oriented incidence exceeds width")
    reverse = np.full((n, 32), len(flat), np.int32)
    reverse[flat[order], np.arange(len(flat)) - np.repeat(np.cumsum(counts) - counts, counts)] = (
        order
    )
    return dict(quads=groups.astype(np.int32), incidence=reverse, turn=use)


def geodesics(n, bonds, links, graph, piv, task):
    """Positive costs before path selection. Large orders use a landmark cover."""
    if n <= 512:
        from scipy.sparse import csr_matrix
        from scipy.sparse.csgraph import shortest_path

        g = np.zeros((n, n), "f")
        for i, j in graph:
            g[i, j] = g[j, i] = 1.0 if (i, j) in bonds else 1.0 / links.get((i, j), 1.0)
        return shortest_path(csr_matrix(g), directed=False).astype("f")
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra

    pairs = sorted(graph)
    src, dst = np.asarray(pairs, dtype=np.int32).T
    cost = np.asarray([1.0 if e in bonds else 1.0 / links.get(e, 1.0) for e in pairs], float)
    g = csr_matrix((cost, (src, dst)), shape=(n, n))
    return np.ascontiguousarray(dijkstra(g, indices=piv, directed=False).T, dtype="f")


def host(example, task="A", pad=True, plaquette=True):
    """Copy only the three permitted observations. No device array is retained."""
    obs = observed(example)
    n = len(obs["feats"])
    if n < 4:
        raise ValueError("At least four sites are required")
    m = max(32, 1 << (n - 1).bit_length()) if pad and n <= 512 else n
    dense = m <= 64
    links = reliability(obs["feats"], obs["chords"], task == "R2" or not plaquette)
    bonds = set(links) if task == "R2" else {(i, i + 1) for i in range(n - 1)}
    trusted = {e for e, w in links.items() if w > 0.5}
    selected = obs | dict(chords=np.asarray(sorted(trusted), np.int64).reshape(-1, 2))
    b = prepare(selected, task, Config())
    parent = b["jumps"][0]
    if task == "R1":
        parent = _tree(n, bonds, trusted, {})[0][0]
    graph = (
        bonds
        | set(links)
        | {(min(i, int(p)), max(i, int(p))) for i, p in enumerate(parent) if i != p}
    )
    modes = np.ascontiguousarray(
        obs["M"].transpose(1, 0, 2) / np.float32(np.sqrt(len(obs["M"]))), dtype="f"
    )
    if modes.shape[1:] != (64, 4):
        raise ValueError("Expected 64 samples with four coordinates")
    if task == "A":
        # Preserve every supported block correlation, including edges outside the tree.
        extra, _ = correlated_spans(obs["feats"], modes, trusted, Config().neighbors)
        graph.update(extra)
        links.update({e: 1.0 for e in extra})
    gram = (modes.transpose(0, 2, 1) @ modes).reshape(n, 16)
    raw0 = np.column_stack((b["feats"], gram, b["parent_info"]))
    piv = choose(raw0)
    paths = geodesics(n, bonds, links, graph, piv, task)
    landmarks = paths[:, piv] if n <= 512 else paths
    probe = orthogonal_probe(landmarks, piv, b["feats"], modes, task)
    confidence = np.zeros(n, "f")
    degree = np.zeros(n, "f")
    for e, w in links.items():
        degree[list(e)] += 1
        confidence[list(e)] = np.maximum(confidence[list(e)], w)
    left = np.r_[0, confidence[:-1]]
    right = np.r_[confidence[1:], 0]
    boundary = np.maximum(np.abs(confidence - left), np.abs(confidence - right))
    raw = np.column_stack(
        (raw0, landmark_probe(landmarks, piv), degree, confidence, boundary, b["star_valid"])
    ).astype("f")
    assert raw.shape == (n, 48)
    anchor = np.zeros(n, bool)
    anchor[piv] = True
    idx, extra = (None, None) if dense else support(n, graph, links)
    if n <= 512:
        grid = np.broadcast_to(np.arange(n, dtype=np.int32), (n, n))
        path = paths
        conn = np.zeros((n, n), "f")
        edge = np.zeros((n, n), "f")
        for i, j in bonds:
            conn[i, j] = conn[j, i] = 1.0
        for (i, j), w in links.items():
            edge[i, j] = edge[j, i] = w
        use = np.zeros((n, n), bool)
        if idx is not None:
            rows, cols = np.nonzero(idx >= 0)
            use[rows, idx[rows, cols]] = True
        else:
            use = paths <= 2.001
    else:
        grid = np.concatenate((idx, extra), 1)
        x = np.maximum(grid, 0)
        path = np.abs(np.arange(n)[:, None] - x).astype("f")
        for a in landmarks.T:
            path = np.minimum(path, a[:, None] + a[x])
        edge = np.zeros_like(path)
        conn = np.zeros_like(path)
        use = (grid >= 0) & (np.arange(grid.shape[1]) < FIXED)
        for i, j in graph:
            for a, c in ((i, j), (j, i)):
                loc = np.flatnonzero(idx[a] == c)
                conn[a, loc] = float((i, j) in bonds)
                edge[a, loc] = links.get((i, j), 0.0)
                path[a, loc] = 1.0 if (i, j) in bonds else 1.0 / links.get((i, j), 1.0)

    def extend(x, fill=0):
        if n == m:
            return np.ascontiguousarray(x)
        return np.pad(x, ((0, m - n),) + ((0, 0),) * (x.ndim - 1), constant_values=fill)

    def square(x):
        return (
            np.pad(x, ((0, m - n), (0, m - n)) + ((0, 0),) * (x.ndim - 2))
            if n < m
            else np.ascontiguousarray(x)
        )

    data = dict(
        task=task,
        raw=extend(raw),
        modes=extend(modes),
        live=np.arange(m) < n,
        cov=extend(b["cov"]),
        radii=extend(b["radii"]),
        anchor=extend(anchor),
        piv=np.pad(piv, (0, RANK - len(piv))),
        ap=np.arange(RANK) < len(piv),
        tree=extend(frames(parent, raw)),
        probe=extend(probe),
        boundary=extend(boundary),
        path=square(path),
        edge=square(edge),
        bond=square(conn),
        local=square(use),
    )
    if task == "A":
        # Calibrate the observation metric once, before device placement.
        calibrated = 1.58 * np.power(path.astype(float) + 0.05, 2.0 / 3.0)
        gap = np.abs(grid - np.arange(n)[:, None])
        data["continuum"] = square(
            np.where((edge > 0.75) & (gap > 1), 2.95, calibrated).astype("f")
        )
    if dense:
        # Keep the entire 4 by 4 cross-sample block. Form it once per observation.
        z = modes.transpose(0, 2, 1).reshape(4 * n, 64)
        blocks = (z @ z.T).reshape(n, 4, n, 4).transpose(0, 2, 1, 3)
        data["opm"] = square(blocks.reshape(n, n, 16))
    else:
        data["fixed"] = extend(idx, -1)
        if n > 512:
            data["candidates"] = grid
            data["landmarks"] = landmarks
    for name, value in woodbury(b["chain"], probe, raw).items():
        data[name] = extend(value, 1.0 if name == "diag" else 0.0)
    active_stars = extend(b["stars"])
    if m > n:
        active_stars[n:] = np.arange(n, m)[:, None]
    data.update(incidence(active_stars, extend(b["star_valid"]), links, m, dense))
    return data


def preprocess(o, example, task="A", **kw):
    return o.convert(host(example, task, **kw))
