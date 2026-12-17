"""Benchmark graph families and pair-tensor generators.

Families
  A  outerplanar nested chord graphs: backbone chain plus a non-crossing arc system
     grouped into stems (treewidth <= 2, arcs spanning up to N).
  B  family A plus one or two crossing stems between distant loops (genus 1 / 2).
  C  2D grid (row-major index) and random planar Delaunay triangulation (x-sorted index).

Pair-tensor generators on G (one N x N matrix per channel):
  heat     exp(-d_G(i, j) / tau)                      graph hop distance
  yukawa   exp(-kappa r_ij) / (r_ij + delta)          r from a 3D classical-MDS embedding of d_G
  attn     row softmax of (q_i . k_j)/sqrt(8) - d_G/tau, q, k from smooth graph features
  noise    each channel adds i.i.d. Gaussian noise at relative level ``noise``
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import torch
from scipy.sparse.csgraph import shortest_path
from scipy.spatial import Delaunay

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from planar_trimul import Graph  # noqa: E402


def nested_arcs(n: int, rng: np.random.Generator, min_loop: int = 3, stem=(3, 9), density: float = 0.55):
    """Random non-crossing stems built recursively on [lo, hi)."""
    arcs = []

    def fill(lo, hi, depth):
        i = lo
        while i < hi - (2 * stem[0] + min_loop):
            if rng.random() < density:
                span_max = hi - i
                L = int(rng.integers(stem[0], stem[1] + 1))
                span = int(rng.integers(2 * L + min_loop, max(2 * L + min_loop + 1, span_max + 1)))
                j = i + span - 1
                if j >= hi:
                    i += 1
                    continue
                for t in range(L):
                    arcs.append((i + t, j - t))
                if depth < 60:
                    fill(i + L, j - L + 1, depth + 1)
                i = j + 1
            else:
                i += int(rng.integers(1, 6))

    fill(0, n, 0)
    return np.array(arcs, dtype=np.int64).reshape(-1, 2)


def family_a(n: int, seed: int = 0) -> Graph:
    rng = np.random.default_rng(seed)
    return Graph.chain_plus_chords(n, nested_arcs(n, rng))


def family_b(n: int, seed: int = 0, genus: int = 1) -> Graph:
    rng = np.random.default_rng(seed)
    arcs = nested_arcs(n, rng)
    paired = np.zeros(n, bool)
    paired[arcs.ravel()] = True
    free = np.flatnonzero(~paired)
    extra = []
    for _ in range(genus):
        # crossing stem between two distant unpaired runs
        a = int(rng.choice(free[free < n // 2]))
        c = int(rng.choice(free[free > n // 2]))
        L = int(rng.integers(4, 8))
        extra += [(a + t, c - t) for t in range(L) if a + t < c - t]
    return Graph.chain_plus_chords(n, np.concatenate([arcs, np.array(extra, dtype=np.int64).reshape(-1, 2)]))


def family_c_grid(n: int) -> Graph:
    s = int(round(np.sqrt(n)))
    assert s * s == n, "grid family needs a square N"
    idx = np.arange(n).reshape(s, s)
    e = np.concatenate([np.stack([idx[:, :-1].ravel(), idx[:, 1:].ravel()], 1),
                        np.stack([idx[:-1, :].ravel(), idx[1:, :].ravel()], 1)])
    return Graph(n, e, np.ones(len(e)))


def family_c_delaunay(n: int, seed: int = 0) -> Graph:
    rng = np.random.default_rng(seed)
    pts = rng.random((n, 2))
    pts = pts[np.argsort(pts[:, 0])]
    tri = Delaunay(pts).simplices
    e = np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [0, 2]]])
    e = np.unique(np.sort(e, 1), axis=0)
    return Graph(n, e.astype(np.int64), np.ones(len(e)))


FAMILIES = {
    "A_outerplanar": lambda n, s=0: family_a(n, s),
    "B_genus1": lambda n, s=0: family_b(n, s, 1),
    "B_genus2": lambda n, s=0: family_b(n, s, 2),
    "C_grid": lambda n, s=0: family_c_grid(n),
    "C_delaunay": lambda n, s=0: family_c_delaunay(n, s),
}


def graph_distance(g: Graph) -> np.ndarray:
    return shortest_path(g.adjacency(), unweighted=True, directed=False).astype(np.float32)


def mds3(D: np.ndarray, seed: int = 0) -> np.ndarray:
    """Classical MDS: top-3 eigenvectors of -1/2 J D^2 J (matrix-free Lanczos)."""
    n = D.shape[0]
    D2 = D.astype(np.float64) ** 2
    rm = D2.mean(1)
    gm = rm.mean()

    def mv(x):
        x = x.ravel()
        y = D2 @ x - rm * x.sum() - np.full(n, rm @ x) + gm * x.sum()
        return -0.5 * y

    op = spla.LinearOperator((n, n), matvec=mv, dtype=np.float64)
    vals, vecs = spla.eigsh(op, k=3, which="LA", v0=np.random.default_rng(seed).standard_normal(n))
    return vecs * np.sqrt(np.maximum(vals, 0))


class PairGenerator:
    """Produces channel chunks of A and B for one graph without holding all C channels."""

    def __init__(self, g: Graph, seed: int = 0, noise: float = 1e-3, kinds=("heat", "yukawa", "attn")):
        self.g = g
        self.n = g.n
        self.noise = noise
        self.kinds = kinds
        self.seed = seed
        self.D = torch.from_numpy(graph_distance(g))
        X = mds3(self.D.numpy(), seed)
        self.R = torch.cdist(torch.from_numpy(X).float(), torch.from_numpy(X).float())
        # smooth features: first 8 nontrivial Laplacian eigenvectors via MDS coordinates + distance profiles
        rng = np.random.default_rng(seed + 7)
        anchors = rng.choice(self.n, 8, replace=False)
        feat = torch.exp(-self.D[:, anchors] / 6.0)
        self.feat = (feat - feat.mean(0)) / (feat.std(0) + 1e-6)

    def channel(self, side: int, c: int) -> torch.Tensor:
        rng = np.random.default_rng((self.seed, side, c))
        kind = self.kinds[c % len(self.kinds)]
        if kind == "heat":
            K = torch.exp(-self.D / float(rng.uniform(1.0, 16.0)))
        elif kind == "yukawa":
            kappa = float(rng.uniform(0.05, 0.5))
            scale = float(self.R[self.R > 0].median())
            r = self.R / scale
            K = torch.exp(-kappa * 8 * r) / (r + 0.05)
        else:
            Wq = torch.from_numpy(rng.standard_normal((8, 8))).float()
            Wk = torch.from_numpy(rng.standard_normal((8, 8))).float()
            logits = (self.feat @ Wq) @ (self.feat @ Wk).T / np.sqrt(8) - self.D / float(rng.uniform(2.0, 12.0))
            K = torch.softmax(logits, -1) * self.n
        K = K / K.std()
        if self.noise:
            g = torch.Generator().manual_seed(int(rng.integers(2 ** 31)))
            K = K + self.noise * torch.randn(K.shape, generator=g)
        sign = 1.0 if rng.random() < 0.5 else -1.0
        return sign * K

    def chunk(self, c0: int, c1: int, device="cpu", dtype=torch.float32):
        A = torch.stack([self.channel(0, c) for c in range(c0, c1)])
        B = torch.stack([self.channel(1, c) for c in range(c0, c1)])
        return A.to(device=device, dtype=dtype), B.to(device=device, dtype=dtype)
