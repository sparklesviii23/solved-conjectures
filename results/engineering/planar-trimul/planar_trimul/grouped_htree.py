"""Bridge 3B: nested (H^2-tree) storage of the far cores.

Leaf clusters keep their grouped bases Q_{g,u} [b x r]. A parent t with children (l, r') gets the
nested basis Q_t = blockdiag(Q_l, Q_r') T_{g,t} with a transfer matrix T_{g,t} [2r x r], chosen as the
dominant left singular directions of the children's core rows. A block pair (t1, t2) is stored at the
coarsest level where all its leaf pairs are far (and its parent's are not); its core is
S_{t1 t2} = T_{t1}^T [[S_l1l2, S_l1r2], [S_r1l2, S_r1r2]] T_{t2} (r x r per channel). Storage drops from
F r^2 C (flat) to O(M) cores plus O(M G r^2) transfer entries. The format is lossy: every merged level
truncates 2r directions to r. ``to_flat`` rebuilds leaf cores through the transfer chains so the error
can be measured.

This is a storage format for the state between blocks; the v3 block itself runs on flat cores.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass
class HTreeCores:
    M: int
    G: int
    r: int
    C: int
    transfers: dict = field(default_factory=dict)  # (level, node) -> [G, 2r, r]
    blocks: dict = field(default_factory=dict)  # (level, t1, t2) -> core [C, r, r]
    leaf_far: np.ndarray | None = None

    def nbytes(self, itemsize: int = 4) -> int:
        n = sum(v.size for v in self.transfers.values()) + sum(v.size for v in self.blocks.values())
        return n * itemsize

    def to_flat(self, far_pairs: np.ndarray) -> np.ndarray:
        """Leaf cores [F, C, r, r] for the given far pairs (in that order)."""
        G, r, C = self.G, self.r, self.C
        Cg = C // G
        L = int(round(np.log2(self.M)))

        out = np.zeros((len(far_pairs), C, r, r), dtype=np.float32)
        for i, (u, v) in enumerate(far_pairs):
            for lev in range(L + 1):
                t1, t2 = u >> (L - lev), v >> (L - lev)
                if (lev, t1, t2) in self.blocks:
                    S = self.blocks[(lev, t1, t2)].reshape(G, Cg, r, r)
                    Au = self._down(lev, t1, u, L)  # [G, r_leaf, r_node]
                    Av = self._down(lev, t2, v, L)
                    out[i] = np.einsum("gip,gcpq,gjq->gcij", Au, S, Av).reshape(C, r, r)
                    break
        return out

    def _down(self, level, node, leaf, L):
        """Leaf-basis coordinates of node basis vectors: Q_node = Q_leaf-path * A, A [G, r, r]."""
        G, r = self.G, self.r
        A = np.broadcast_to(np.eye(r), (G, r, r)).copy()
        t = node
        for lev in range(level, L):
            child = leaf >> (L - lev - 1)
            T = self.transfers[(lev, t)]  # [G, 2r, r]: node coords in terms of (child_l, child_r) coords
            half = (child & 1) * r
            A = T[:, half:half + r, :] @ A  # child coords of node basis
            t = child
        return A


def build_htree(cores: np.ndarray, far_pairs: np.ndarray, M: int, G: int) -> HTreeCores:
    """cores [F, C, r, r] (leaf far cores in far_pairs order) -> nested storage."""
    F, C, r, _ = cores.shape
    Cg = C // G
    L = int(round(np.log2(M)))
    if 1 << L != M:
        raise ValueError("hierarchical storage needs a power-of-two number of leaves")
    far = np.zeros((M, M), bool)
    far[far_pairs[:, 0], far_pairs[:, 1]] = True
    idx = {(int(u), int(v)): i for i, (u, v) in enumerate(far_pairs)}
    # level-l block cores, starting at the leaves; dict (t1, t2) -> [G, Cg, r, r]
    level_cores = {k: cores[i].reshape(G, Cg, r, r) for k, i in idx.items()}
    allfar = far.copy()
    ht = HTreeCores(M, G, r, C, leaf_far=far)
    for lev in range(L - 1, -1, -1):  # merge level lev+1 -> lev
        nc = 1 << lev
        child_far = allfar
        parent_far = child_far.reshape(nc, 2, nc, 2).all(axis=(1, 3))
        # transfer matrices from the rows of the cores that will be merged
        new_cores = {}
        for t in range(nc):  # setup-size loops over tree nodes
            rows = []
            for t2 in np.flatnonzero(parent_far[t]):
                blk = [[level_cores[(2 * t + i, 2 * t2 + j)] for j in range(2)] for i in range(2)]
                rows.append(np.concatenate([np.concatenate([blk[i][0], blk[i][1]], -1) for i in range(2)], -2))
                # rows: [G, Cg, 2r, 2r]
            if not rows:
                continue
            Xr = np.concatenate([x.transpose(0, 2, 1, 3).reshape(G, 2 * r, -1) for x in rows], -1)
            cols = [x.transpose(0, 3, 1, 2).reshape(G, 2 * r, -1) for x in rows]  # column space, for t as t2
            U, _, _ = np.linalg.svd(Xr, full_matrices=False)
            ht.transfers[(lev, t)] = U[..., :r].astype(np.float32)
        for t in range(nc):
            if (lev, t) not in ht.transfers:
                # node never merged as a row; build its transfer from its column appearances
                cols = []
                for t1 in np.flatnonzero(parent_far[:, t]):
                    blk = [[level_cores[(2 * t1 + i, 2 * t + j)] for j in range(2)] for i in range(2)]
                    full = np.concatenate([np.concatenate([blk[i][0], blk[i][1]], -1) for i in range(2)], -2)
                    cols.append(full.transpose(0, 3, 1, 2).reshape(G, 2 * r, -1))
                if cols:
                    U, _, _ = np.linalg.svd(np.concatenate(cols, -1), full_matrices=False)
                    ht.transfers[(lev, t)] = U[..., :r].astype(np.float32)
        for t1, t2 in np.argwhere(parent_far):
            blk = [[level_cores[(2 * t1 + i, 2 * t2 + j)] for j in range(2)] for i in range(2)]
            full = np.concatenate([np.concatenate([blk[i][0], blk[i][1]], -1) for i in range(2)], -2)
            T1, T2 = ht.transfers[(lev, t1)], ht.transfers[(lev, t2)]
            new_cores[(int(t1), int(t2))] = np.einsum("gip,gcij,gjq->gcpq", T1, full, T2)
        # child blocks that do not merge further are stored at level lev + 1
        for (a, b2), S in level_cores.items():
            if not parent_far[a // 2, b2 // 2]:
                ht.blocks[(lev + 1, a, b2)] = S.reshape(C, r, r).astype(np.float32)
        level_cores = new_cores
        allfar = parent_far
    for (a, b2), S in level_cores.items():
        ht.blocks[(0, a, b2)] = S.reshape(C, r, r).astype(np.float32)
    return ht
