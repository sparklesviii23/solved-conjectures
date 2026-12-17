"""Stage 1: vertex orderings, 2D spectral embedding and balanced KD cluster tree.

A layout maps the N vertices of a graph G = (V, E) to N_pad = M * b slots, grouped
into M contiguous leaves of b slots. Slots with index >= N in ``perm`` are padding
and carry zero rows and columns of every pair tensor.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
import torch

ORDERINGS = ("planar_2d_spectral", "linear_1d", "random")
V2_ORDERINGS = ORDERINGS + ("dual_tree",)


@dataclass
class Graph:
    """Weighted undirected graph on N vertices; ``edges`` is int64[E, 2]."""

    n: int
    edges: np.ndarray
    weights: np.ndarray

    @staticmethod
    def chain_plus_chords(n: int, chords, w_chain: float = 1.0, w_chord: float = 4.0) -> "Graph":
        chain = np.stack([np.arange(n - 1), np.arange(1, n)], 1)
        chords = np.asarray(chords, dtype=np.int64).reshape(-1, 2)
        edges = np.concatenate([chain, chords], 0)
        weights = np.concatenate([np.full(len(chain), w_chain), np.full(len(chords), w_chord)])
        return Graph(n, edges.astype(np.int64), weights.astype(np.float64))

    def adjacency(self) -> sp.csr_matrix:
        i, j = self.edges[:, 0], self.edges[:, 1]
        keep = i != j
        i, j, w = i[keep], j[keep], self.weights[keep]
        W = sp.coo_matrix((np.r_[w, w], (np.r_[i, j], np.r_[j, i])), shape=(self.n, self.n)).tocsr()
        W.sum_duplicates()
        return W


@dataclass
class TreeNode:
    level: int
    leaf_start: int
    leaf_count: int
    box: np.ndarray  # (xmin, ymin, xmax, ymax)
    children: tuple = ()


@dataclass
class Layout:
    ordering: str
    n: int
    b: int
    m: int
    perm: np.ndarray  # int64[N_pad]: slot -> original vertex (>= n means padding)
    inv_perm: np.ndarray  # int64[N_pad]: original vertex (or padding id) -> slot
    coords: np.ndarray  # float64[N, 2]
    leaf_boxes: np.ndarray  # float32[M, 4]
    tree_nodes: list = field(default_factory=list)

    @property
    def n_pad(self) -> int:
        return self.m * self.b

    def leaf_of_vertex(self) -> np.ndarray:
        return self.inv_perm[: self.n] // self.b

    # ---- pair-tensor permutation (exact; P Y P^T = (P A P^T)(P B P^T)^T) ----
    def permute(self, X: torch.Tensor) -> torch.Tensor:
        """[..., N, N] in original order -> [..., N_pad, N_pad] in leaf order (zero padded)."""
        n, n_pad = self.n, self.n_pad
        pad = n_pad - n
        if pad:
            X = torch.nn.functional.pad(X, (0, pad, 0, pad))
        p = torch.as_tensor(self.perm, device=X.device)
        return X.index_select(-2, p).index_select(-1, p)

    def unpermute(self, Xp: torch.Tensor) -> torch.Tensor:
        q = torch.as_tensor(self.inv_perm[: self.n], device=Xp.device)
        return Xp.index_select(-2, q).index_select(-1, q)


def spectral_coords(graph: Graph, seed: int = 0) -> np.ndarray:
    """2nd and 3rd eigenvectors of L_sym = I - D^-1/2 W D^-1/2, rescaled by D^-1/2.

    Uses shift-invert Lanczos around a small negative shift, so the factorization
    is a sparse LU of a positive definite matrix (fill-in O(N^1.5) for planar graphs).
    """
    W = graph.adjacency()
    deg = np.asarray(W.sum(1)).ravel()
    dinv = 1.0 / np.sqrt(np.maximum(deg, 1e-12))
    Dm = sp.diags(dinv)
    L = sp.identity(graph.n, format="csc") - (Dm @ W @ Dm).tocsc()
    rng = np.random.default_rng(seed)
    v0 = rng.standard_normal(graph.n)
    vals, vecs = spla.eigsh(L, k=3, sigma=-1e-3, which="LM", v0=v0)
    order = np.argsort(vals)
    vecs = vecs[:, order]
    xy = vecs[:, 1:3] * dinv[:, None]
    # deterministic sign convention
    for a in range(2):
        if xy[np.argmax(np.abs(xy[:, a])), a] < 0:
            xy[:, a] = -xy[:, a]
    return xy


def _kd_split(points_idx, coords, leaf_lo, m, b, level, slots, nodes, pad_counter):
    """Balanced recursive bisection; fills ``slots`` with vertex ids per leaf."""
    pts = coords[points_idx]
    if len(points_idx):
        box = np.array([*pts.min(0), *pts.max(0)])
    else:
        box = np.array([np.nan] * 4)
    node = TreeNode(level, leaf_lo, m, box)
    nodes.append(node)
    if m == 1:
        assert len(points_idx) <= b
        npad = b - len(points_idx)
        pads = np.arange(pad_counter[0], pad_counter[0] + npad)
        pad_counter[0] += npad
        slots[leaf_lo * b:(leaf_lo + 1) * b] = np.r_[points_idx, pads]
        return node
    ml = m // 2
    n = len(points_idx)
    nl = int(np.ceil(n * ml / m))
    nl = min(nl, ml * b)
    nl = max(nl, n - (m - ml) * b)
    var = pts.var(0) if n else np.zeros(2)
    axis = int(np.argmax(var))
    order = np.lexsort((points_idx, pts[:, axis])) if n else np.zeros(0, dtype=np.int64)
    left, right = points_idx[order[:nl]], points_idx[order[nl:]]
    c0 = _kd_split(left, coords, leaf_lo, ml, b, level + 1, slots, nodes, pad_counter)
    c1 = _kd_split(right, coords, leaf_lo + ml, m - ml, b, level + 1, slots, nodes, pad_counter)
    node.children = (c0, c1)
    return node


def nested_core(graph: Graph):
    """Split the non-backbone edges into a maximal non-crossing (nested) arc set and crossing bridges.

    The backbone is the chain 0-1-...-(N-1). Arcs are scanned by increasing left end (longest first)
    and kept when they nest with every kept arc; the rest are bridges. O(E log E).
    """
    e = np.sort(graph.edges, 1)
    e = e[(e[:, 1] - e[:, 0]) > 1]
    e = np.unique(e, axis=0)
    order = np.lexsort((-e[:, 1], e[:, 0]))
    e = e[order]
    keep = np.zeros(len(e), bool)
    stack: list = []  # right ends of open kept arcs
    for idx, (i, j) in enumerate(e):  # setup only
        while stack and stack[-1] < i:
            stack.pop()
        if not stack or j <= stack[-1]:
            keep[idx] = True
            stack.append(j)
    return e[keep], e[~keep]


def vertex_tree(n: int, arcs: np.ndarray) -> np.ndarray:
    """Parent array of the dual (vertex) tree of a nested arc system on a chain.

    parent(j) = i for an arc (i, j); parent(v) = i for the innermost arc (i, j) with i < v < j and v
    not a closing end; vertices outside every arc hang from the virtual root -1. Its preorder is the
    sequence order, and the subtree of an opening end i is exactly the interval [i, j].
    """
    parent = np.full(n, -1, dtype=np.int64)
    close = np.full(n, -1, dtype=np.int64)
    close[arcs[:, 0]] = arcs[:, 1]
    is_close = np.zeros(n, bool)
    is_close[arcs[:, 1]] = True
    opener = np.full(n, -1, dtype=np.int64)
    opener[arcs[:, 1]] = arcs[:, 0]
    stack: list = []
    for v in range(n):  # setup only, O(N)
        if is_close[v]:
            parent[v] = opener[v]
            stack.pop()
            continue
        parent[v] = stack[-1] if stack else -1
        if close[v] >= 0:
            stack.append(v)
    return parent


def _crossings(lo: int, hi: int, arcs: np.ndarray) -> np.ndarray:
    """c[p - lo] = number of edges between [lo, p) and [p, hi) for p in [lo, hi] (backbone included)."""
    inside = arcs[(arcs[:, 0] >= lo) & (arcs[:, 1] < hi)]
    diff = np.zeros(hi - lo + 2, dtype=np.int64)
    np.add.at(diff, inside[:, 0] - lo + 1, 1)
    np.add.at(diff, inside[:, 1] - lo + 1, -1)
    c = np.cumsum(diff)[: hi - lo + 1] + 1
    c[0] = c[-1] = 0
    return c


def _dual_split(lo, hi, m, b, arcs, level, slots, nodes, pad_counter, cut_counts, balance):
    n = hi - lo
    node = TreeNode(level, len(slots) and 0, m, np.array([lo, 0.0, max(hi - 1, lo), 0.0]))
    node.leaf_start = _dual_split.leaf_cursor
    nodes.append(node)
    if m == 1:
        assert n <= b
        pads = np.arange(pad_counter[0], pad_counter[0] + b - n)
        pad_counter[0] += b - n
        st = _dual_split.leaf_cursor * b
        slots[st:st + b] = np.r_[np.arange(lo, hi), pads]
        _dual_split.leaf_cursor += 1
        return node
    ml = m // 2
    p_min = max(n - (m - ml) * b, 0)
    p_max = min(ml * b, n)
    target = n * ml / m
    w = balance * n
    a, z = int(max(p_min, np.floor(target - w))), int(min(p_max, np.ceil(target + w)))
    if a > z:
        a = z = int(min(max(round(target), p_min), p_max))
    c = _crossings(lo, hi, arcs)[a:z + 1]
    cand = np.flatnonzero(c == c.min())
    p = a + int(cand[np.argmin(np.abs(a + cand - target))])
    cut_counts.append(int(c.min()))
    c0 = _dual_split(lo, lo + p, ml, b, arcs, level + 1, slots, nodes, pad_counter, cut_counts, balance)
    c1 = _dual_split(lo + p, hi, m - ml, b, arcs, level + 1, slots, nodes, pad_counter, cut_counts, balance)
    node.children = (c0, c1)
    return node


def dual_tree_layout(graph: Graph, b: int = 64, pow2_leaves: bool = False, fill: float = 1.0,
                     balance: float = 1 / 6) -> Layout:
    """Dual-tree ordering for chain + chord graphs (families A, B).

    Vertices are taken in the preorder of the dual tree of the nested arc core (the sequence order).
    The order is bisected recursively; every cut lies within ``balance`` x size of the weighted
    centroid (so each side holds between 1/3 and 2/3 of the vertices) and, inside that window, at a
    position crossed by the fewest edges (nested arcs and bridges). Leaf capacity is b with a fill
    target ``fill``; leaves are contiguous intervals of the preorder, i.e. connected unions of dual-tree
    subtrees, so the leaf boxes below are 1D intervals.
    """
    n = graph.n
    m = -(-n // max(1, int(b * fill)))
    if pow2_leaves:
        m = 1 << int(np.ceil(np.log2(max(m, 1))))
    core, bridges = nested_core(graph)
    arcs = np.concatenate([core, bridges]) if len(bridges) else core
    slots = np.empty(m * b, dtype=np.int64)
    nodes: list = []
    cuts: list = []
    _dual_split.leaf_cursor = 0
    _dual_split(0, n, m, b, arcs, 0, slots, nodes, [n], cuts, balance)
    perm = slots
    inv = np.empty_like(perm)
    inv[perm] = np.arange(m * b)
    coords = np.stack([np.arange(n, dtype=np.float64), np.zeros(n)], 1)
    boxes = np.zeros((m, 4), dtype=np.float32)
    for node in nodes:
        if node.leaf_count == 1:
            real = perm[node.leaf_start * b:(node.leaf_start + 1) * b]
            real = real[real < n]
            boxes[node.leaf_start] = (real.min(), 0, real.max(), 0)
    lay = Layout("dual_tree", n, b, m, perm, inv, coords, boxes, nodes)
    lay.cut_crossings = cuts
    lay.n_bridges = len(bridges)
    return lay


def build_layout(graph: Graph, ordering: str = "planar_2d_spectral", b: int = 64,
                 pow2_leaves: bool = False, seed: int = 0) -> Layout:
    """Build one of the orderings with a balanced tree of leaf size ``b``.

    ``pow2_leaves`` pads M up to a power of two (needed by the hierarchical tree).
    """
    if ordering == "dual_tree":
        return dual_tree_layout(graph, b=b, pow2_leaves=pow2_leaves)
    n = graph.n
    m = -(-n // b)
    if pow2_leaves:
        m = 1 << int(np.ceil(np.log2(max(m, 1))))
    if ordering == "planar_2d_spectral":
        coords = spectral_coords(graph, seed)
    elif ordering == "linear_1d":
        coords = np.stack([np.arange(n, dtype=np.float64), np.zeros(n)], 1)
    elif ordering == "random":
        rank = np.random.default_rng(seed + 12345).permutation(n)
        coords = np.stack([rank.astype(np.float64), np.zeros(n)], 1)
    else:
        raise ValueError(f"unknown ordering {ordering!r}; choose from {ORDERINGS}")
    slots = np.empty(m * b, dtype=np.int64)
    nodes: list = []
    _kd_split(np.arange(n), coords, 0, m, b, 0, slots, nodes, [n])
    perm = slots
    inv = np.empty_like(perm)
    inv[perm] = np.arange(m * b)
    boxes = np.zeros((m, 4), dtype=np.float32)
    for node in nodes:
        if node.leaf_count == 1:
            boxes[node.leaf_start] = node.box
    return Layout(ordering, n, b, m, perm, inv, coords, boxes, nodes)
