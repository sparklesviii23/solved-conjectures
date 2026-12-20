# (c) 2026 Vlad-Andrei Pomirleanu
"""Boundary permutation, dual adjacency, and a symmetric transport budget."""

from dataclasses import dataclass
import numpy as np


class Array:
    xp = np
    cat = staticmethod(lambda v, axis=-1: np.concatenate(v, axis=axis))
    zeros = staticmethod(np.zeros)
    float = staticmethod(lambda v: np.asarray(v, np.float64))
    clip = staticmethod(np.clip)


@dataclass
class Faces:
    boundary: tuple
    face: np.ndarray
    arc: np.ndarray
    corner: np.ndarray
    degree: np.ndarray
    branch: np.ndarray
    parent: np.ndarray
    stacks: tuple
    body: np.ndarray
    genus: int


def cycles(permutation):
    seen = np.zeros(len(permutation), bool)
    result = []
    for i in range(len(permutation)):
        if seen[i]:
            continue
        row = []
        j = i
        while not seen[j]:
            row.append(int(j))
            seen[j] = True
            j = permutation[j]
        if j != i:
            raise ValueError("Invalid rotation")
        result.append(tuple(row))
    return tuple(result)


def decompose(mates):
    n = len(mates)
    idx = np.arange(n)
    mate = np.where(mates >= 0, mates, idx)
    if not np.all(mate[mate] == idx):
        raise ValueError("Expected an involution")
    rotation = np.r_[mate, n]
    boundary = cycles((rotation + 1) % (n + 1))
    count = int((idx < mate).sum())
    g2 = 1 + count - len(boundary)
    if g2 % 2 or g2 < 0:
        raise ValueError("Invalid Euler characteristic")
    face = np.zeros(n + 1, np.int32)
    arc = np.full(n + 1, -1, np.int32)
    corner = np.zeros(n + 1, np.float64)
    degree = np.zeros(len(boundary), np.int32)
    branch = np.zeros(len(boundary), bool)
    serial = 0
    for f, row in enumerate(boundary):
        face[list(row)] = f
        stops = [k for k, u in enumerate(row) if u == n or mates[u] >= 0]
        degree[f] = sum(u != n and mates[u] >= 0 for u in row)
        lengths = []
        for a, b in zip(stops, stops[1:] + [stops[0] + len(row)]):
            lengths.append(b - a - 1)
            for k in range(a + 1, b):
                u = row[k % len(row)]
                arc[u] = serial
                corner[u] = min(k - a, b - k)
            serial += 1
        branch[f] = degree[f] >= 3 or (
            degree[f] == 2 and n not in row and min(lengths) != max(lengths)
        )
    stacks = []
    body = np.full(n, -1, np.int32)
    parent = np.full(len(boundary), -1, np.int32)
    for i, j in enumerate(mates):
        if i >= j or (i > 0 and mates[i - 1] == j + 1):
            continue
        rung = []
        while i < j and mates[i] == j:
            body[i] = body[j] = len(stacks)
            rung.append((i, int(j)))
            i += 1
            j -= 1
        stacks.append(np.array(rung, np.int32))
        a = face[rung[0][0]]
        for k, b in rung:
            parent[face[b]] = a
    return Faces(
        boundary,
        face[:-1],
        arc[:-1],
        corner[:-1],
        degree,
        branch,
        parent,
        tuple(stacks),
        body,
        g2 // 2,
    )


def genus_with_incidence(mates, i, j):
    """Add two new darts immediately before the specified ordered positions."""
    n = len(mates)
    rot = list(range(n + 1))
    for k, m in enumerate(mates):
        if m >= 0:
            rot[k] = int(m)
    darts = []
    for k in range(n + 1):
        if k == i:
            darts.append(n + 1)
        if k == j:
            darts.append(n + 2)
        darts.append(k)
    next_index = np.empty(n + 3, np.int32)
    next_index[darts] = np.roll(darts, -1)
    ext = np.array(rot + [n + 2, n + 1])
    return (2 + int((mates >= 0).sum()) // 2 - len(cycles(next_index[ext]))) // 2


@dataclass
class Cohomology:
    root: int
    dual: np.ndarray
    basis: np.ndarray
    distance: np.ndarray
    route: np.ndarray


def face_basis(v):
    return boundary_basis(v.part, v.graph)


def boundary_basis(part, q):
    """Integral coordinates from all oriented face boundaries except the exterior."""
    m = len(part.pairs)
    if q.genus or len(q.boundary) != m + 1:
        raise ValueError("A planar ribbon is required")
    root = next(t for t, cycle in enumerate(q.boundary) if len(q.face) in cycle)
    dual = q.face[part.pairs]
    boundary = np.zeros((m + 1, m), np.int8)
    col = np.arange(m)
    boundary[dual[:, 0], col] = 1
    boundary[dual[:, 1], col] = -1
    # Paths from the exterior give dual cut coordinates over the integers.
    route = np.zeros((m + 1, m), np.int32)
    adj = [[] for _ in range(m + 1)]
    for k, (a, b) in enumerate(dual):
        adj[a].append((b, k, -1))
        adj[b].append((a, k, 1))
    seen = {root}
    queue = [root]
    for face in queue:
        for j, k, sign in adj[face]:
            if j in seen:
                continue
            seen.add(j)
            queue.append(j)
            route[j] = route[face]
            route[j, k] = sign
    if len(seen) != m + 1:
        raise ValueError("Disconnected dual")
    keep = np.arange(m + 1) != root
    basis = boundary[keep]
    # The dual tree is oriented. An integral right inverse proves unimodularity.
    if not np.array_equal(basis @ route[keep].T, np.eye(m, dtype=np.int32)):
        raise ValueError("Invalid oriented boundary basis")
    depth = (route * route).sum(-1)
    distance = depth[:, None] + depth[None, :] - 2 * route @ route.T
    return Cohomology(root, dual, basis, distance, route)
