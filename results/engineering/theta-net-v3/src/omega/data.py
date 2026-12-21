# (c) 2026 Vlad-Andrei Pomirleanu
"""One target-free topology at a time. Vlad-Andrei Pomirleanu."""

from collections import deque

import numpy as np


def observed(example):
    """Whitelist the observations. No target, contact label or matching is read."""
    return {k: example[k] for k in ("feats", "M", "chords")}


def _neighbors(n, edges):
    adj = [[] for _ in range(n)]
    for i, j in sorted(edges):
        adj[i].append(j)
        adj[j].append(i)
    return adj


def _pad(adj, width):
    table = np.full((len(adj), width), -1, dtype=np.int32)
    for i, row in enumerate(adj):
        if len(row) > width:
            raise ValueError("Topology exceeds the input degree bound")
        table[i, : len(row)] = row
    return table


def _expand(types, used):
    """Additional input-only hypotheses. Codes 2 and 3 allow wobble and other pairs."""
    extra = {}
    n = len(types)
    for code in (2, 3):
        for gap in (11, 7, 5, 17, 13, 23):
            for i in range(n - gap):
                j = i + gap
                if i in used or j in used:
                    continue
                pair = {int(types[i]), int(types[j])}
                if (code == 2 and pair == {2, 3}) or (
                    code == 3 and pair not in ({0, 3}, {1, 2}, {2, 3})
                ):
                    extra[(i, j)] = code
                    used.update((i, j))
    return extra


def _tree(n, bonds, links, extra):
    # Search all mandatory edges and optional proposals. A component root has
    # identity transport. Disconnected topologies require explicit bridges.
    rank = {e: 0 for e in bonds}
    rank.update({e: 1 for e in links if e not in bonds})
    rank.update(extra)
    adj = _neighbors(n, rank)
    parent = np.full(n, -1, np.int32)
    depth = np.zeros(n, np.int32)
    kind = np.zeros(n, np.int32)
    parent[0] = 0
    q = deque([0])
    while q:
        i = q.popleft()
        for j in adj[i]:
            if parent[j] < 0:
                parent[j] = i
                depth[j] = depth[i] + 1
                kind[j] = rank[min(i, j), max(i, j)]
                q.append(j)
    if np.any(parent < 0):
        raise ValueError("Disconnected observation graph")
    jumps = [parent]
    while (1 << len(jumps)) <= int(depth.max()):
        jumps.append(jumps[-1][jumps[-1]])
    return tuple(jumps), depth, kind


def _static(n, layout, cfg, piv, required):
    # Residuals cannot touch pivot sites. Their incident entries already have
    # dedicated cross slots. The static subgraph is symmetric by construction.
    occupied = set(map(int, piv))
    cap = layout.k - cfg.dynamic
    adj = [set() for _ in range(n)]
    for i, j in sorted(required):
        if i not in occupied and j not in occupied:
            adj[i].add(j)
            adj[j].add(i)
    if max(map(len, adj)) > cap:
        raise ValueError("Required graph does not fit. No bond was discarded")
    for d in range(1, cap // 2 + 2):
        for i in range(n - d):
            j = i + d
            if i not in occupied and j not in occupied and len(adj[i]) < cap and len(adj[j]) < cap:
                adj[i].add(j)
                adj[j].add(i)
    return _pad([sorted(v) for v in adj], cap)


def correlated_spans(x, modes, links, window):
    """Propose bridges from observed block averages of the random field.

    Search a bounded number of spans per center. Exclude known links. Apply a
    dimension-dependent screening cutoff and keep at most two new incidences.
    """
    inside = x[:, 13] > 0.5
    boundary = np.flatnonzero(np.diff(np.r_[False, inside, False]))
    spans = boundary.reshape(-1, 2)
    if len(spans) < 2:
        return {}, modes
    centers = spans.sum(1) // 2
    group = np.full(len(x), -1, np.int32)
    pooled = []
    smooth = modes.copy()
    for k, (i, j) in enumerate(spans):
        group[i:j] = k
        avg = modes[i:j].mean(0)
        pooled.append(avg.reshape(-1))
        smooth[i:j] = 0.5 * (modes[i:j] + avg)
    a = np.stack(pooled)
    a = a / np.sqrt((a * a).sum(-1, keepdims=True) + 1e-8)
    blocked = {(group[i], group[j]) for i, j in links}
    degree = np.zeros(len(a), np.int32)
    candidates = []
    cutoff = np.sqrt(2 * np.log(max(2, window) * 16) / a.shape[1])
    for i, vector in enumerate(a):
        last = min(i + 1 + window, len(a))
        score = a[i + 1 : last] @ vector
        for offset in np.flatnonzero(score > cutoff):
            j = i + 1 + int(offset)
            if (i, j) not in blocked:
                candidates.append((-float(score[offset]), i, j))
    extra = {}
    for _, i, j in sorted(candidates):
        if degree[i] < 2 and degree[j] < 2:
            extra[(int(centers[i]), int(centers[j]))] = 3
            degree[i] += 1
            degree[j] += 1
    return extra, smooth


def landmark_paths(n, edges, piv):
    """Unweighted graph distances to the stored columns. No all-pairs expansion."""
    if len(piv) == n:
        g = np.full((n, n), n, np.int32)
        np.fill_diagonal(g, 0)
        for i, j in edges:
            g[i, j] = g[j, i] = 1
        for k in range(n):
            np.minimum(g, g[:, k, None] + g[None, k, :], out=g)
        return g
    adj = _neighbors(n, edges)
    paths = []
    for root in piv:
        d = [n] * n
        d[root] = 0
        q = deque([int(root)])
        while q:
            i = q.popleft()
            for j in adj[i]:
                if d[j] == n:
                    d[j] = d[i] + 1
                    q.append(j)
        paths.append(d)
    return np.ascontiguousarray(np.array(paths, np.int32).T)


def landmark_probe(paths, piv):
    """Three graph contrasts from a deterministic farthest-point cover."""
    chosen = 0
    score = paths[piv, chosen]
    contrasts = []
    for _ in range(3):
        far = int(score.argmax())
        opposite = int(paths[piv, far].argmax())
        contrasts.append(paths[:, far] - paths[:, opposite])
        score = np.minimum(score, paths[piv, far])
    g = np.stack(contrasts, 1).astype(np.float32)
    return g / np.maximum(np.abs(g).max(0), 1)


def prepare(example, task, cfg):
    """Build CPU metadata for one graph. The device materializes only this graph."""
    if task not in ("A", "D", "R1", "R2"):
        raise ValueError(task)
    values = observed(example)
    x = np.array(values["feats"], dtype=np.float32, copy=True)
    n = len(x)
    layout = cfg.layout(n)
    raw = np.asarray(values["chords"], dtype=np.int64).reshape(-1, 2)
    if raw.size and (raw.min() < 0 or raw.max() >= n or np.any(raw[:, 0] == raw[:, 1])):
        raise ValueError("Invalid input edge")
    links = {tuple(sorted(map(int, e))) for e in raw}
    bonds = links if task == "R2" else {(i, i + 1) for i in range(n - 1)}
    adj = _neighbors(n, bonds)
    link_adj = _neighbors(n, links)
    if x.shape != (n, 20) or not np.isfinite(x).all():
        raise ValueError("Invalid node features")
    extra = {}
    if task == "R1":
        x[:, 4:] = 0
        x[:, 4:8] = np.roll(x[:, :4], 1, axis=0)
        x[:, 8:12] = np.roll(x[:, :4], -1, axis=0)
        x[0, 4:8] = 0
        x[-1, 8:12] = 0
        for i, j in links:
            x[i, 12:16] += x[j, :4]
            x[j, 12:16] += x[i, :4]
        extra = _expand(x[:, :4].argmax(1), {u for e in links for u in e})
    elif task in ("A", "D"):
        # The original first twelve columns are absolute periodic coordinates.
        x[:, :12] = 0
    m = np.asarray(values["M"], dtype=np.float32)
    if m.ndim != 3 or m.shape[1:] != (n, 4) or not np.isfinite(m).all() or m.shape[0] < 1:
        raise ValueError("Invalid sample tensor")
    modes = np.ascontiguousarray(m.transpose(1, 0, 2) / np.float32(np.sqrt(m.shape[0])))
    if task == "A" and cfg.use_spans:
        extra, modes = correlated_spans(x, modes, links, cfg.neighbors)
    graph = bonds | links | (set(extra) if task == "A" else set())
    jumps, depth, kind = _tree(n, bonds, links, extra)
    # Pad the scan with identity-root compositions for fixed CUDA shapes.
    if task in ("A", "D", "R2") and n <= 256:
        while len(jumps) < (n - 1).bit_length():
            jumps = (*jumps, jumps[-1][jumps[-1]])
    types = x[:, :5].argmax(1)
    if task == "R2":
        # Bondi radii in input order H,C,N,O,F. Values are in angstroms.
        radii = np.array([1.20, 1.70, 1.55, 1.52, 1.47], np.float32)[types]
        # Covalent-radius sums are a prior. The learned metric can change them.
        cov = np.array([0.31, 0.76, 0.71, 0.66, 0.57], np.float32)[types]
    else:
        radii = np.full(n, 2.4 if task == "R1" else 0.85, np.float32)
        cov = np.full(n, 2.95 if task == "R1" else 0.75, np.float32)
    stars = np.zeros((n, 3), np.int32)
    star_valid = np.zeros(n, bool)
    frames = np.zeros(n, bool)
    for i, row in enumerate(adj):
        if task != "R2":
            row = [j for j in (i - 1, i + 1, i + 2, i - 2, i + 3, i - 3) if 0 <= j < n]
        stars[i, : min(3, len(row))] = row[:3]
        frames[i] = len(row) >= 2
        star_valid[i] = len(row) >= 3
    chain = np.asarray([(i, i + 1) in bonds for i in range(n - 1)], np.float32)
    if layout.dense:
        piv = np.arange(n, dtype=np.int32)
        static = np.zeros((n, 0), np.int32)
    else:
        piv = ((2 * np.arange(layout.p) + 1) * n // (2 * layout.p)).astype(np.int32)
        static = _static(n, layout, cfg, piv, graph)
    paths = landmark_paths(n, graph, piv)
    # Dense metadata is built once. Tree distances differ from graph distances.
    tree_paths = (
        landmark_paths(n, [(i, jumps[0][i]) for i in range(1, n)], piv)
        if layout.dense
        else np.zeros((0, 0), np.int32)
    )
    probe = landmark_probe(paths, piv)
    position = np.full(n, -1, np.int32)
    position[piv] = np.arange(layout.p)
    edge_type = np.eye(4, dtype=np.float32)[kind]
    orientation = np.sign(np.arange(n) - jumps[0]).astype(np.float32)
    parent_info = np.column_stack((edge_type, orientation)).astype(np.float32)
    return dict(
        layout=layout,
        task=task,
        feats=x,
        modes=modes,
        kind=kind,
        jumps=jumps,
        depth=depth,
        parent_info=parent_info,
        bonds=_pad(adj, 4),
        links=_pad(link_adj, 4),
        radii=radii,
        cov=cov,
        chain=chain,
        stars=stars,
        star_valid=star_valid,
        frames=frames,
        piv=piv,
        position=position,
        paths=paths,
        tree_paths=tree_paths,
        probe=probe,
        static=static,
    )


def stream(o, examples, task, cfg):
    for example in examples:
        yield o.convert(prepare(example, task, cfg))


def fixture(n, seed=0, task="A"):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, 20)).astype("f")
    if task == "R1":
        x[:, :4] = np.eye(4)[rng.integers(4, size=n)]
    if task == "R2":
        x[:, :5] = np.eye(5)[rng.integers(5, size=n)]
        links = np.column_stack((np.arange(n - 1), np.arange(1, n)))
    else:
        links = np.array([(i, n - 1 - i) for i in range(0, n // 2, 5)], np.int32)
    return dict(feats=x, chords=links.reshape(-1, 2), M=rng.normal(size=(64, n, 4)).astype("f"))
