"""v5: GPU-resident sparsity tables for the contraction (built once per structure, uploaded once).

Notation: M leaves, near pairs e = (u, v) (index into the near list), far pairs f = (u, v) (index into the
compact far list), N(u) = {k : (u, k) near}. All lists are flat (no padding); a term is evaluated as one
``mx.gather_mm`` over its list followed by one segment sum (a single scatter-add), so nothing in the block's
hot path builds an index array on the CPU.

  t1  (e; ea, eb): k in N(u) & N(v)                        A_n[u,k] B_n[v,k]^T  (near x near)
  t2  (e; ea, fb): k in N(u), (v, k) far                   PA[u,k] S_b[v,k]^T   -> M2[e]  (b x r)
  t3  (e; fa, eb): k in N(v), (u, k) far                   S_a[u,k] PB[v,k]^T   -> M3[e]  (r x b)
  corr (f; ea, eb): far output f, k in N(u) & N(v)         LA LB^T - RA RB^T    (r x r)
  fmap / nmap [M * M]: compact far index / near index of the pair (u, k), -1 elsewhere.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None


def _i32(x):
    return mx.array(np.ascontiguousarray(x, dtype=np.int32))


class CSRTables:
    def __init__(self, far: np.ndarray):
        far = np.asarray(far, bool)
        M = far.shape[0]
        near = ~far
        self.M = M
        nu, nv = np.nonzero(near)
        fu, fv = np.nonzero(far)
        self.E, self.F = len(nu), len(fu)
        nid = np.full((M, M), -1, np.int64)
        nid[nu, nv] = np.arange(self.E)
        fid = np.full((M, M), -1, np.int64)
        fid[fu, fv] = np.arange(self.F)
        self.near_id, self.far_id = nid, fid
        t1, t2, t3, cr = [], [], [], []
        for e, (u, v) in enumerate(zip(nu, nv)):
            for k in np.flatnonzero(near[u] & near[v]):
                t1.append((e, nid[u, k], nid[v, k]))
            for k in np.flatnonzero(near[u] & far[v]):
                t2.append((e, nid[u, k], fid[v, k]))
            for k in np.flatnonzero(far[u] & near[v]):
                t3.append((e, fid[u, k], nid[v, k]))
        for f, (u, v) in enumerate(zip(fu, fv)):
            for k in np.flatnonzero(near[u] & near[v]):
                cr.append((f, nid[u, k], nid[v, k]))
        t1, t2, t3, cr = (np.array(x, np.int64).reshape(-1, 3) for x in (t1, t2, t3, cr))
        self.n_t1, self.n_t2, self.n_t3, self.n_corr = len(t1), len(t2), len(t3), len(cr)
        # CSR of t1 for the fused near kernel (rows are sorted by e by construction)
        self.t1_ptr = _i32(np.searchsorted(t1[:, 0], np.arange(self.E + 1)))
        self.t1_e, self.t1_ea, self.t1_eb = (_i32(t1[:, i]) for i in range(3))
        self.t2_e, self.t2_ea, self.t2_fb = (_i32(t2[:, i]) for i in range(3))
        self.t3_e, self.t3_fa, self.t3_eb = (_i32(t3[:, i]) for i in range(3))
        self.c_f, self.c_ea, self.c_eb = (_i32(cr[:, i]) for i in range(3))
        self.near_u, self.near_v = _i32(nu), _i32(nv)
        self.far_u, self.far_v = _i32(fu), _i32(fv)
        self.fmap = _i32(fid.reshape(-1))
        self.nmap = _i32(nid.reshape(-1))
        mx.eval(self.t1_ptr, self.fmap, self.nmap)

    @staticmethod
    def batch_index(idx, cw):
        """[n] block indices -> [n, cw] indices into a [blocks * cw] flattened batch."""
        return idx[:, None] * cw + mx.arange(cw, dtype=mx.int32)[None, :]
