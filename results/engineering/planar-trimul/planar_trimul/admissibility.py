"""Stage 2: strong admissibility with the mandatory graph-edge near-field override.

Leaf level (flat H^2-BLR) and level-by-level (hierarchical tree) partitions are built
with vectorized NumPy array operations; no loop runs over block pairs.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import torch

from .planar_layout import Graph, Layout


def box_diam(boxes: np.ndarray) -> np.ndarray:
    return np.hypot(boxes[:, 2] - boxes[:, 0], boxes[:, 3] - boxes[:, 1])


def box_dist(bu: np.ndarray, bv: np.ndarray) -> np.ndarray:
    """Pairwise Euclidean distance between axis-aligned boxes, shape [len(bu), len(bv)]."""
    dx = np.maximum(0, np.maximum(bu[:, None, 0] - bv[None, :, 2], bv[None, :, 0] - bu[:, None, 2]))
    dy = np.maximum(0, np.maximum(bu[:, None, 1] - bv[None, :, 3], bv[None, :, 1] - bu[:, None, 3]))
    return np.hypot(dx, dy)


def is_far(boxes: np.ndarray, eta: float) -> np.ndarray:
    d = box_diam(boxes).astype(np.float64)
    dist = box_dist(boxes.astype(np.float64), boxes.astype(np.float64))
    far = np.maximum(d[:, None], d[None, :]) <= eta * dist
    far &= dist > 0
    np.fill_diagonal(far, False)
    return far


def edge_block_mask(graph: Graph, layout: Layout) -> np.ndarray:
    """Boolean [M, M]: True where some edge (i, j) has i in leaf u and j in leaf v (symmetric)."""
    leaf = layout.leaf_of_vertex()
    e = graph.edges
    mask = np.zeros((layout.m, layout.m), dtype=bool)
    mask[leaf[e[:, 0]], leaf[e[:, 1]]] = True
    mask[leaf[e[:, 1]], leaf[e[:, 0]]] = True
    return mask


def _bucketize(keys: np.ndarray, lists: list) -> list:
    """Group variable-length index lists into power-of-two padded buckets."""
    lens = np.array([len(x) for x in lists])
    width = 1 << np.ceil(np.log2(np.maximum(lens, 1))).astype(int)
    out = []
    for w in np.unique(width):
        sel = np.flatnonzero(width == w)
        K = np.zeros((len(sel), w), dtype=np.int64)
        mask = np.zeros((len(sel), w), dtype=np.float32)
        for row, i in enumerate(sel):  # setup only
            K[row, : lens[i]] = lists[i]
            K[row, lens[i]:] = lists[i][0]
            mask[row, : lens[i]] = 1
        out.append((torch.from_numpy(keys[sel].astype(np.int64)), torch.from_numpy(K), torch.from_numpy(mask)))
    return out


@dataclass
class BlockPlan:
    """Flat leaf-level partition: far blocks (low rank) and near-field neighbour lists."""

    m: int
    b: int
    far: torch.Tensor  # bool[M, M], symmetric
    nidx: torch.Tensor  # int64[M, d]: near partners of each cluster (padded with own index)
    nval: torch.Tensor  # float[M, d]: 1 for a real partner, 0 for padding
    eta: float
    geometric_far_fraction: float
    pairs: torch.Tensor | None = None  # int64[P, 2]: all near (u, k), unpadded
    triples: torch.Tensor | None = None  # int64[T, 3]: (u, v, k) with u, v in N(k)
    row_buckets: list | None = None  # [(keys[n,1], K[n,D], mask[n,D])]: near k of each row u
    pair_buckets: list | None = None  # [(keys[n,2], K[n,D], mask[n,D])]: common near k of (u, v)

    def __post_init__(self):
        if self.pairs is None:
            near = ~self.far.numpy()
            self.pairs = torch.from_numpy(np.argwhere(near).astype(np.int64))
            k_of = []
            for k in range(self.m):  # setup only: enumerate the near-near support
                nk = np.flatnonzero(near[:, k])
                uu, vv = np.meshgrid(nk, nk, indexing="ij")
                k_of.append(np.stack([uu.ravel(), vv.ravel(), np.full(uu.size, k)], 1))
            self.triples = torch.from_numpy(np.concatenate(k_of).astype(np.int64))
        if self.row_buckets is None:
            near = ~self.far.cpu().numpy()
            rows = [np.flatnonzero(near[u]) for u in range(self.m)]
            self.row_buckets = _bucketize(np.arange(self.m)[:, None], rows)
            nf = near.astype(np.int64)
            common = nf @ nf.T  # |N(u) & N(v)|
            uv = np.argwhere(common > 0)
            lists = [np.flatnonzero(near[u] & near[v]) for u, v in uv]  # setup only
            self.pair_buckets = _bucketize(uv, lists)

    @property
    def far_fraction(self) -> float:
        return float(self.far.float().mean())

    @property
    def near_degree(self) -> int:
        return int(self.nidx.shape[1])

    def to(self, device, dtype=torch.float32) -> "BlockPlan":
        return BlockPlan(self.m, self.b, self.far.to(device), self.nidx.to(device),
                         self.nval.to(device=device, dtype=dtype), self.eta, self.geometric_far_fraction,
                         self.pairs.to(device), self.triples.to(device),
                         [tuple(x.to(device) for x in bk[:2]) + (bk[2].to(device=device, dtype=dtype),) for bk in self.row_buckets],
                         [tuple(x.to(device) for x in bk[:2]) + (bk[2].to(device=device, dtype=dtype),) for bk in self.pair_buckets])

    @property
    def mean_near_degree(self) -> float:
        return float(self.pairs.shape[0]) / self.m

    @staticmethod
    def from_far(far: np.ndarray, b: int, eta: float = float("nan"), geo: float = float("nan")) -> "BlockPlan":
        far = np.asarray(far, dtype=bool)
        far = far & far.T
        np.fill_diagonal(far, False)
        m = far.shape[0]
        near = ~far
        deg = near.sum(1)
        d = int(deg.max())
        # stable vectorized compaction of near partners
        order = np.argsort(~near, axis=1, kind="stable")[:, :d]
        valid = np.take_along_axis(near, order, 1)
        nidx = np.where(valid, order, np.arange(m)[:, None])
        return BlockPlan(m, b, torch.from_numpy(far), torch.from_numpy(nidx.astype(np.int64)),
                         torch.from_numpy(valid.astype(np.float32)), eta, geo)


def leaf_plan(graph: Graph, layout: Layout, eta: float = 1.0, edge_override: bool = True) -> BlockPlan:
    geo = is_far(layout.leaf_boxes, eta)
    far = geo.copy()
    if edge_override:
        far &= ~edge_block_mask(graph, layout)
    return BlockPlan.from_far(far, layout.b, eta, float(geo.mean()))


@dataclass
class TreePartition:
    """Hierarchical partition for M = 2^L leaves. ``far[l]`` is int64[n_l, 2] of (t, s)
    cluster pairs at level l (cluster size N_pad / 2^l); ``near`` is int64[n, 2] at leaf level."""

    levels: int
    b: int
    far: list
    near: np.ndarray
    eta: float

    def block_count(self) -> int:
        return sum(len(f) for f in self.far) + len(self.near)

    def sparsity_constant(self) -> int:
        """Maximum number of blocks in one block row over all levels (C_sp)."""
        c = 0
        for lev, f in enumerate(self.far):
            if len(f):
                c = max(c, np.bincount(f[:, 0], minlength=1 << lev).max())
        if len(self.near):
            c = max(c, np.bincount(self.near[:, 0]).max())
        return int(c)


def tree_partition(graph: Graph | None, layout: Layout, eta: float = 1.0, edge_override: bool = True) -> TreePartition:
    m = layout.m
    L = int(round(np.log2(m)))
    if 1 << L != m:
        raise ValueError("hierarchical partition needs a power-of-two leaf count (build_layout(pow2_leaves=True))")
    boxes = layout.leaf_boxes.astype(np.float64)
    edges = edge_block_mask(graph, layout) if (edge_override and graph is not None) else np.zeros((m, m), bool)
    active = np.ones((1, 1), dtype=bool)
    far_levels = []
    near = np.zeros((0, 2), dtype=np.int64)
    for lev in range(L + 1):
        nc = 1 << lev
        span = m // nc
        bx = boxes.reshape(nc, span, 4)
        cb = np.stack([bx[:, :, 0].min(1), bx[:, :, 1].min(1), bx[:, :, 2].max(1), bx[:, :, 3].max(1)], 1)
        adm = is_far(cb, eta)
        e_l = edges.reshape(nc, span, nc, span).any(axis=(1, 3))
        adm &= ~e_l
        adm &= adm.T
        far_l = active & adm
        far_levels.append(np.argwhere(far_l).astype(np.int64))
        rest = active & ~adm
        if lev == L:
            near = np.argwhere(rest).astype(np.int64)
        else:
            active = np.kron(rest, np.ones((2, 2), dtype=bool)).astype(bool)
    return TreePartition(L, layout.b, far_levels, near, eta)
