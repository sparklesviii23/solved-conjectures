# (c) 2026 Vlad-Andrei Pomirleanu
"""Dense O(N^3) 2-simplicial pair-tensor baseline.

State: pair tensor Z in R^{N x N x c_z}.

Input embedding:
  z_ij = W_l f_i + W_r f_j + E_rel[clip(j - i, -32, 32)] + E_chord[A_ij] + W_J J_ij,
  J_ij = vec( sum_s M_si M_sj^T / S )                     (explicit outer-product coupling M^T M)
Block (Pre-LayerNorm residual), repeated L times:
  triangle multiplicative update, outgoing:   x_ij = sum_k a_ik b_jk      O(N^3 c)
  triangle multiplicative update, incoming:   x_ij = sum_k a_ki b_kj      O(N^3 c)
  triangle attention, starting node:  o_ij = sum_k softmax_k(q_ij.k_ik / sqrt(c) + b_jk) v_ik
  triangle attention, ending node:    the same on Z^T                     O(N^3 c)
  transition MLP
Coordinate head:
  distances  d_ij = exp(w . LN(z_ij + z_ji) + b),  d_ii = 0;
  coordinates by classical multidimensional scaling of d (top 3 eigenpairs of -1/2 J D^2 J).

`lean=True` evaluates the same function in row / channel chunks (inference only), so the peak
memory is about five pair tensors instead of about ten. In training each block is a gradient
checkpoint (activations recomputed in the backward pass), which keeps N = 256 below the 8 GB limit.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

from dataclasses import dataclass

import mlx.core as mx
import mlx.nn as nn
import numpy as np

RELPOS = 32


@dataclass
class DenseConfig:
    n_in: int = 20
    c_z: int = 64
    L: int = 4
    heads: int = 4
    c_m: int = 4
    chunk: int = 64
    checkpoint: bool = True
    name: str = "Dense"


def _row_chunks(N, chunk):
    for i0 in range(0, N, chunk):
        yield i0, min(N, i0 + chunk)


class TriMul(nn.Module):
    def __init__(self, c, outgoing=True):
        super().__init__()
        self.outgoing = outgoing
        self.norm = nn.LayerNorm(c)
        self.ap, self.ag, self.bp, self.bg = (nn.Linear(c, c) for _ in range(4))
        self.onorm = nn.LayerNorm(c)
        self.out = nn.Linear(c, c)
        self.gate = nn.Linear(c, c)

    def _mul(self, a, b):
        if self.outgoing:   # x_ij = sum_k a_ik b_jk
            x = a.transpose(2, 0, 1) @ b.transpose(2, 1, 0)
        else:               # x_ij = sum_k a_ki b_kj
            x = a.transpose(2, 1, 0) @ b.transpose(2, 0, 1)
        return x.transpose(1, 2, 0)

    def __call__(self, z, lean=False, chunk=64):
        if not lean:
            zn = self.norm(z)
            a = mx.sigmoid(self.ag(zn)) * self.ap(zn)
            b = mx.sigmoid(self.bg(zn)) * self.bp(zn)
            x = self._mul(a, b)
            return z + mx.sigmoid(self.gate(zn)) * self.out(self.onorm(x))
        N, _, c = z.shape
        zn = self.norm(z)
        mx.eval(zn)
        xs = []
        g = 16
        for c0 in range(0, c, g):
            sl = slice(c0, c0 + g)
            a = mx.sigmoid(zn @ self.ag.weight[sl].T + self.ag.bias[sl]) * (zn @ self.ap.weight[sl].T + self.ap.bias[sl])
            b = mx.sigmoid(zn @ self.bg.weight[sl].T + self.bg.bias[sl]) * (zn @ self.bp.weight[sl].T + self.bp.bias[sl])
            xs.append(self._mul(a, b))
            mx.eval(xs[-1])
        x = mx.concatenate(xs, axis=-1)
        mx.eval(x)
        del xs
        rows = []
        for i0, i1 in _row_chunks(N, chunk):
            r = z[i0:i1] + mx.sigmoid(self.gate(zn[i0:i1])) * self.out(self.onorm(x[i0:i1]))
            mx.eval(r)
            rows.append(r)
        return mx.concatenate(rows, axis=0)


class TriAtt(nn.Module):
    def __init__(self, c, heads, starting=True):
        super().__init__()
        self.starting = starting
        self.h = heads
        self.ch = c // heads
        self.norm = nn.LayerNorm(c)
        self.q = nn.Linear(c, c, bias=False)
        self.k = nn.Linear(c, c, bias=False)
        self.v = nn.Linear(c, c, bias=False)
        self.b = nn.Linear(c, heads, bias=False)
        self.g = nn.Linear(c, c)
        self.o = nn.Linear(c, c)

    def _att(self, zn, bias, i0, i1):
        N = zn.shape[1]
        zr = zn[i0:i1]
        sh = lambda t: t.reshape(i1 - i0, N, self.h, self.ch).transpose(0, 2, 1, 3)  # noqa: E731
        q, k, v = sh(self.q(zr)), sh(self.k(zr)), sh(self.v(zr))
        o = mx.fast.scaled_dot_product_attention(q, k, v, scale=self.ch ** -0.5, mask=bias)
        o = o.transpose(0, 2, 1, 3).reshape(i1 - i0, N, self.h * self.ch)
        return self.o(mx.sigmoid(self.g(zr)) * o)

    def __call__(self, z, lean=False, chunk=64):
        if not self.starting:
            z = z.transpose(1, 0, 2)
        N = z.shape[0]
        zn = self.norm(z)
        bias = self.b(zn).transpose(2, 0, 1)[None]                    # (1, h, N_j, N_k)
        if not lean:
            out = z + self._att(zn, bias, 0, N)
        else:
            mx.eval(zn, bias)
            rows = []
            for i0, i1 in _row_chunks(N, chunk):
                r = z[i0:i1] + self._att(zn, bias, i0, i1)
                mx.eval(r)
                rows.append(r)
            out = mx.concatenate(rows, axis=0)
        return out if self.starting else out.transpose(1, 0, 2)


class Transition(nn.Module):
    def __init__(self, c):
        super().__init__()
        self.norm = nn.LayerNorm(c)
        self.l1 = nn.Linear(c, 4 * c)
        self.l2 = nn.Linear(4 * c, c)

    def __call__(self, z, lean=False, chunk=64):
        if not lean:
            return z + self.l2(nn.relu(self.l1(self.norm(z))))
        rows = []
        for i0, i1 in _row_chunks(z.shape[0], chunk):
            r = z[i0:i1] + self.l2(nn.relu(self.l1(self.norm(z[i0:i1]))))
            mx.eval(r)
            rows.append(r)
        return mx.concatenate(rows, axis=0)


def _run_block(blk, z):
    for mod in blk:
        z = mod(z)
    return z


def _block_ckpt(blk):
    """Gradient checkpoint of one block: activations are recomputed in the backward pass."""
    def fn(params, z):
        for mod, p in zip(blk, params):
            mod.update(p)
        return _run_block(blk, z)
    params = [m.trainable_parameters() for m in blk]
    ck = mx.checkpoint(fn)
    return lambda z: ck(params, z)


class DensePairTensor(nn.Module):
    def __init__(self, cfg: DenseConfig):
        super().__init__()
        self.cfg = cfg
        c = cfg.c_z
        self.left = nn.Linear(cfg.n_in, c)
        self.right = nn.Linear(cfg.n_in, c)
        self.rel = nn.Embedding(2 * RELPOS + 1, c)
        self.chord = nn.Embedding(2, c)
        self.opm = nn.Linear(cfg.c_m * cfg.c_m, c)
        self.blocks = [[TriMul(c, True), TriMul(c, False), TriAtt(c, cfg.heads, True),
                        TriAtt(c, cfg.heads, False), Transition(c)] for _ in range(cfg.L)]
        self.head_norm = nn.LayerNorm(c)
        self.head = nn.Linear(c, 1)
        self.head.bias = mx.array([np.log(8.0)], dtype=mx.float32)

    def embed(self, feats, M, chord_adj, lean=False):
        N = feats.shape[0]
        S = M.shape[0]
        lf, rf = self.left(feats), self.right(feats)
        ii = mx.arange(N)
        rows = []
        for i0, i1 in (_row_chunks(N, self.cfg.chunk) if lean else [(0, N)]):
            rel = mx.clip(ii[None, :] - mx.arange(i0, i1)[:, None], -RELPOS, RELPOS) + RELPOS
            J = mx.einsum("sic,sjd->ijcd", M[:, i0:i1], M).reshape(i1 - i0, N, -1) / S
            r = lf[i0:i1, None] + rf[None] + self.rel(rel) + self.chord(chord_adj[i0:i1]) + self.opm(J)
            if lean:
                mx.eval(r)
            rows.append(r)
        return rows[0] if len(rows) == 1 else mx.concatenate(rows, axis=0)

    def __call__(self, feats, M, chord_adj, lean=False):
        z = self.embed(feats, M, chord_adj, lean)
        for blk in self.blocks:
            if lean:
                for mod in blk:
                    z = mod(z, True, self.cfg.chunk)
                    mx.eval(z)
            elif self.cfg.checkpoint:
                z = _block_ckpt(blk)(z)
            else:
                z = _run_block(blk, z)
        zs = z + z.transpose(1, 0, 2)
        d = mx.exp(self.head(self.head_norm(zs))[..., 0])
        return d * (1.0 - mx.eye(z.shape[0]))

    @staticmethod
    def footprint_bytes(N, c_z, lean=True, train=False, L=4, heads=4):
        pair = N * N * c_z * 4.0
        if train:   # gradient checkpoint per block; calibrated against 2.70 GB measured at N = 256
            return pair * (2 * L + 30) + N ** 3 * heads * 4.0 * 8
        return pair * 5 + 64 * N * N * heads * 4.0 * 2


def classical_mds(D: np.ndarray, dim: int = 3) -> np.ndarray:
    D = np.asarray(D, np.float64)
    N = len(D)
    J = np.eye(N) - 1.0 / N
    Bm = -0.5 * J @ (D ** 2) @ J
    w, V = np.linalg.eigh(Bm)
    o = np.argsort(-w)[:dim]
    return V[:, o] * np.sqrt(np.maximum(w[o], 0.0))
