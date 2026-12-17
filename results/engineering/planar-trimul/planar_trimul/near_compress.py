"""Bridge 5 (v4): near-field memory: chunked resident near store, MLX affine quantization with optional
Hadamard incoherence rotation, and the 16 x 16 sub-block structure analysis.

Sub-blocks. Each b x b near block is cut into (b / t)^2 tiles of size t (t = 16). A tile is
*structural* if it contains a graph edge (i, j) or lies on or next to the diagonal of a diagonal block.
Every other tile is a candidate for low-rank storage. ``subblock_analysis`` measures the structural
fraction and the relative error of storing the other tiles at rank r_sub (best rank r_sub per tile and
channel, by SVD); at r_sub = t it is exact.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None


_HAD = {}


def hadamard(C: int):
    """Orthonormal Walsh-Hadamard matrix (Sylvester), cached."""
    if C not in _HAD:
        import scipy.linalg
        _HAD[C] = mx.array((scipy.linalg.hadamard(C) / np.sqrt(C)).astype(np.float32))
    return _HAD[C]


class QuantNear:
    """Resident near blocks stored with mx.quantize (affine, per group of ``group`` entries along C).
    With ``rotate`` the channel vector is first rotated by an orthonormal Hadamard matrix (incoherence:
    spreads outlier channels over all channels before quantization) and rotated back on read."""

    ROTATE = False

    def __init__(self, near, bits: int, group: int = 64, rotate=None):
        E, b, _, C = near.shape
        self.shape, self.dtype, self.bits, self.group = near.shape, near.dtype, bits, group
        self.rotate = QuantNear.ROTATE if rotate is None else rotate
        flat = near.reshape(E * b * b, C).astype(mx.float32)
        if self.rotate:
            flat = flat @ hadamard(C)
        self.w, self.s, self.z = mx.quantize(flat.astype(mx.float16), group_size=group, bits=bits)
        mx.eval(self.w, self.s, self.z)

    @property
    def nbytes(self):
        return self.w.nbytes + self.s.nbytes + self.z.nbytes

    def get(self, sl=None):
        E, b, _, C = self.shape
        w, s, z = (self.w, self.s, self.z)
        if sl is not None:
            rows = slice(sl.start * b * b, sl.stop * b * b)
            w, s, z = w[rows], s[rows], z[rows]
            E = sl.stop - sl.start
        x = mx.dequantize(w, s, z, group_size=self.group, bits=self.bits)
        if self.rotate:
            x = x.astype(mx.float32) @ hadamard(C).T
        return x.reshape(E, b, b, C).astype(self.dtype)


class NearStore:
    """Near blocks kept as a list of row chunks along E (fp16 arrays or QuantNear), so stage C can
    consume z chunk by chunk and free it while z' is built (at most one extra chunk alive)."""

    def __init__(self, chunks, bounds, shape, dtype):
        self.chunks, self.bounds, self.shape, self.dtype = chunks, bounds, shape, dtype

    @staticmethod
    def from_array(near, rows: int, bits: int = 16):
        E = near.shape[0]
        bounds = [(i, min(E, i + rows)) for i in range(0, E, rows)]
        chunks = []
        for a, b in bounds:
            c = near[a:b]
            chunks.append(QuantNear(c, bits) if bits < 16 else mx.array(c))
            mx.eval(chunks[-1].w if bits < 16 else chunks[-1])
        return NearStore(chunks, bounds, near.shape, near.dtype)

    @property
    def nbytes(self):
        return sum(c.nbytes for c in self.chunks if c is not None)

    def get_chunk(self, i):
        c = self.chunks[i]
        return c.get() if isinstance(c, QuantNear) else c

    def full(self):
        return mx.concatenate([self.get_chunk(i) for i in range(len(self.chunks))], 0)


def _concat_quant(parts, bits):
    q = object.__new__(QuantNear)
    q.w = mx.concatenate([x.w for x in parts], 0)
    q.s = mx.concatenate([x.s for x in parts], 0)
    q.z = mx.concatenate([x.z for x in parts], 0)
    E = sum(x.shape[0] for x in parts)
    q.shape = (E,) + parts[0].shape[1:]
    q.dtype, q.bits, q.group = parts[0].dtype, bits, parts[0].group
    mx.eval(q.w, q.s, q.z)
    return q


def subblock_analysis(near: np.ndarray, near_pairs: np.ndarray, layout, graph, t: int = 16, ranks=(4, 8)):
    """near: [E, b, b, C] numpy (leaf order). Returns the structural tile fraction and, per rank, the
    relative error over all near entries when non-structural tiles are truncated to that rank."""
    E, b, _, C = near.shape
    nt = b // t
    slot = layout.inv_perm[: layout.n]
    lu, li = slot // b, slot % b  # leaf and in-leaf row of every vertex
    structural = np.zeros((E, nt, nt), bool)
    pid = {(int(u), int(v)): e for e, (u, v) in enumerate(near_pairs)}
    for i, j in graph.edges:  # setup-size loop over edges
        for (x, y) in ((i, j), (j, i)):
            e = pid.get((int(lu[x]), int(lu[y])))
            if e is not None:
                structural[e, li[x] // t, li[y] // t] = True
    for e, (u, v) in enumerate(near_pairs):
        if u == v:
            for a in range(nt):
                for d in (-1, 0, 1):
                    if 0 <= a + d < nt:
                        structural[e, a, a + d] = True
    tiles = near.reshape(E, nt, t, nt, t, C).transpose(0, 1, 3, 5, 2, 4)  # [E, nt, nt, C, t, t]
    total = float(np.sum(near.astype(np.float64) ** 2))
    out = dict(tile=t, structural_fraction=float(structural.mean()), n_tiles=int(structural.size))
    rest = tiles[~structural]  # [n_rest, C, t, t]
    if rest.size:
        sv = np.linalg.svd(rest.astype(np.float64), compute_uv=False)  # [n_rest, C, t]
        for r in ranks:
            out[f"rel_err_r{r}"] = float(np.sqrt(np.sum(sv[..., r:] ** 2) / total))
            dense_entries = structural.sum() * t * t + (~structural).sum() * 2 * t * r
            out[f"storage_ratio_r{r}"] = float(dense_entries / (structural.size * t * t))
    return out
