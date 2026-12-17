"""Deterministic synthetic stress generators P1-P5 and the white-noise falsifier (v6).

Every generator takes explicit sizes and a seed and returns float32 torch tensors in leaf order.
The generator parameters are fixed here, before any measurement; the measured properties
(energies, cancellation, error jumps) are reported by ``experiments/exp15_five_theorems.py``, not
asserted by construction.

P1  low-rank state Z with random (non-smooth) coordinates -> gated operands of high numerical rank.
P2  large DC means plus large operand modes orthogonal along the contracted index k.
P3  48-block gated stack on an outerplanar graph (family A) with a one-time injection of dense,
    high-rank content into 4 % of the far block pairs at block 24.
P4  3-index triangle attention with a planar near band, sparse bias spikes, a smooth low-rank bias
    background and keys with three dominant principal axes.
P5  outer recycle loop Z^(tau+1) = Stack(Z_0 + gamma LN(Z^(tau))).
WN  i.i.d. Gaussian operands / logits (no structure at all).
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]


def _gen(seed) -> torch.Generator:
    return torch.Generator().manual_seed(int(seed))


def _orth(n: int, k: int, g: torch.Generator, exclude_ones: bool = False) -> torch.Tensor:
    X = torch.randn(n, k + int(exclude_ones), generator=g, dtype=torch.float64)
    if exclude_ones:
        X[:, 0] = 1.0
    Q = torch.linalg.qr(X).Q
    return (Q[:, 1:] if exclude_ones else Q).float()


def layer_norm(x: torch.Tensor, dim: int = -1, eps: float = 1e-5) -> torch.Tensor:
    mu = x.mean(dim, keepdim=True)
    var = (x - mu).pow(2).mean(dim, keepdim=True)
    return (x - mu) / torch.sqrt(var + eps)


# ----------------------------------------------------------------------------------- gated block
@dataclass
class BlockWeights:
    Wa: torch.Tensor  # [c_h, c_z]
    Wga: torch.Tensor
    Wb: torch.Tensor
    Wgb: torch.Tensor
    Wg: torch.Tensor  # [c_z, c_z]
    Wz: torch.Tensor  # [c_z, c_h]

    @staticmethod
    def random(c_z: int, c_h: int, g: torch.Generator, gate_gain: float = 1.0) -> "BlockWeights":
        def w(o, i, s=1.0):
            return torch.randn(o, i, generator=g) * (s / i ** 0.5)
        return BlockWeights(w(c_h, c_z), w(c_h, c_z, gate_gain), w(c_h, c_z), w(c_h, c_z, gate_gain),
                            w(c_z, c_z), w(c_z, c_h))


def gated_operands(z: torch.Tensor, W: BlockWeights, mask: torch.Tensor | None = None):
    """z [N, N, c_z] -> a, b [c_h, N, N]:  a = sigmoid(W_ga LN z) * (W_a LN z)."""
    zn = layer_norm(z)
    a = torch.sigmoid(zn @ W.Wga.T) * (zn @ W.Wa.T)
    b = torch.sigmoid(zn @ W.Wgb.T) * (zn @ W.Wb.T)
    if mask is not None:
        a, b = a * mask[..., None], b * mask[..., None]
    return a.permute(2, 0, 1).contiguous(), b.permute(2, 0, 1).contiguous()


def block_update(z: torch.Tensor, y: torch.Tensor, W: BlockWeights) -> torch.Tensor:
    """y [c_h, N, N] -> dz [N, N, c_z] = sigmoid(W_g LN z) * W_z LN(y)."""
    zn = layer_norm(z)
    yn = layer_norm(y.permute(1, 2, 0))
    return torch.sigmoid(zn @ W.Wg.T) * (yn @ W.Wz.T)


def run_stack(z: torch.Tensor, weights: list, contract, mask=None, inject=None, collect: bool = False):
    """Residual stack z <- z + dz_l. Even blocks outgoing (Y = A B^T), odd blocks incoming (Y = A^T B,
    evaluated as the outgoing product of the transposes). ``contract(l, A, B) -> Y`` (outgoing form).
    ``inject(l, z) -> z`` is applied before block l (P3 forcing). Returns z (and per-block records)."""
    recs = []
    for l, W in enumerate(weights):
        if inject is not None:
            z = inject(l, z)
        a, b = gated_operands(z, W, mask)
        if l % 2 == 1:
            a, b = a.transpose(-1, -2).contiguous(), b.transpose(-1, -2).contiguous()
        y = contract(l, a, b)
        if l % 2 == 1:
            y = y.transpose(-1, -2)
        z = z + block_update(z, y, W)
        if collect:
            recs.append(dict(a=a, b=b, y=y))
    return (z, recs) if collect else z


# ----------------------------------------------------------------------------------- P1
@dataclass
class P1:
    Z: torch.Tensor  # [N, N, c_z]
    A: torch.Tensor  # [C, N, N]
    B: torch.Tensor
    U: torch.Tensor  # true row coordinates [N, r_true]
    V: torch.Tensor
    W: BlockWeights
    spectrum: tuple


P1_SPECTRUM = (1.0, 0.6, 0.4, 0.25, 0.05, 0.035, 0.025, 0.018)


def p1_bosonic(N: int = 512, c_z: int = 16, c_h: int = 8, seed: int = 0, gate_gain: float = 2.5,
               noise: float = 1e-4, spectrum=P1_SPECTRUM) -> P1:
    """Z_c = U diag(s) H_c V^T with random orthonormal U, V (generic coordinates in R^8)."""
    g = _gen(1000 + seed)
    r = len(spectrum)
    U = _orth(N, r, g) * N ** 0.5
    V = _orth(N, r, g) * N ** 0.5
    s = torch.tensor(spectrum)
    H = torch.randn(c_z, r, r, generator=g)
    Z = torch.einsum("ip,p,cpq,kq->ikc", U, s, H, V) / r ** 0.5
    Z = Z + noise * Z.std() * torch.randn(Z.shape, generator=g)
    W = BlockWeights.random(c_z, c_h, g, gate_gain)
    A, B = gated_operands(Z, W)
    return P1(Z, A, B, U, V, W, tuple(spectrum))


# ----------------------------------------------------------------------------------- P2
@dataclass
class P2:
    A: torch.Tensor  # [C, N, N] with DC
    B: torch.Tensor
    A_ring: torch.Tensor  # the same without the DC part (generator truth)
    B_ring: torch.Tensor
    params: dict = field(default_factory=dict)


def p2_cancellation(N: int = 512, C: int = 4, seed: int = 0, dc: float = 100.0, n_shared: int = 24,
                    n_own: int = 8, sig_own: float = 2.0, rho: float = 0.85, noise: float = 1e-3) -> P2:
    """A = X_s diag(s) S^T + X_a diag(sig_own) V_a^T + DC_A,  B = Y_s diag(s) S^T + Y_b diag(sig_own) W_b^T + DC_B
    with S, V_a, W_b mutually orthogonal k-space modes (all orthogonal to the constant vector), so
    V_a^T W_b = 0 and the own modes cancel exactly in A B^T; s_p = rho^p."""
    g = _gen(2000 + seed)
    s = torch.tensor([rho ** p for p in range(n_shared)])
    As, Bs = [], []
    for _ in range(C):
        K = _orth(N, n_shared + 2 * n_own, g, exclude_ones=True)
        S, Va, Wb = K[:, :n_shared], K[:, n_shared:n_shared + n_own], K[:, n_shared + n_own:]
        Xs, Xa = _orth(N, n_shared, g), _orth(N, n_own, g)
        Ys, Yb = _orth(N, n_shared, g), _orth(N, n_own, g)
        scale = N ** 0.5
        Ar = (Xs * s) @ S.T + (Xa * sig_own) @ Va.T
        Br = (Ys * s) @ S.T + (Yb * sig_own) @ Wb.T
        Ar = scale * (Ar + noise * torch.randn(N, N, generator=g) / N ** 0.5)
        Br = scale * (Br + noise * torch.randn(N, N, generator=g) / N ** 0.5)
        As.append(Ar)
        Bs.append(Br)
    Ar, Br = torch.stack(As), torch.stack(Bs)

    def dc_part():
        row = dc * (1 + 0.1 * torch.randn(C, N, 1, generator=g))
        col = dc * 0.1 * torch.randn(C, 1, N, generator=g)
        return row + col

    return P2(Ar + dc_part(), Br + dc_part(), Ar, Br,
              dict(dc=dc, n_shared=n_shared, n_own=n_own, sig_own=sig_own, rho=rho))


# ----------------------------------------------------------------------------------- P3
def _families():
    p = str(ROOT / "experiments")
    if p not in sys.path:
        sys.path.insert(0, p)
    import graph_families  # noqa: E402
    return graph_families


@dataclass
class P3:
    layout: object
    plan: object
    far: torch.Tensor  # [M, M] bool
    z0: torch.Tensor  # [N_pad, N_pad, c_z] leaf order
    mask: torch.Tensor  # [N_pad, N_pad]
    weights: list
    spike_pairs: np.ndarray  # [P, 2] far block pairs (u < v) receiving the injection
    inject: object  # callable(l, z) -> z
    b: int
    split: int


def p3_stack(N: int = 1024, b: int = 32, C: int = 8, depth: int = 48, seed: int = 0, split: int = 24,
             spike_frac: float = 0.04, spike_amp: float = 1.0, residual_scale: float = 1.0) -> P3:
    """Family-A graph, dual-tree order, eta = 1 plan. At block ``split`` every far pair in a random 4 %
    subset receives i.i.d. Gaussian content of amplitude ``spike_amp`` * std(z) (both (u,v) and (v,u))."""
    from .admissibility import leaf_plan
    from .planar_layout import build_layout
    gf = _families()
    gr = gf.family_a(N, seed)
    lay = build_layout(gr, "dual_tree", b=b)
    plan = leaf_plan(gr, lay, 1.0)
    gen = gf.PairGenerator(gr, seed=4 + seed, noise=1e-3)
    z = torch.stack([gen.channel(0, i) for i in range(C)], -1)
    z = z / z.std()
    zp = lay.permute(z.permute(2, 0, 1)).permute(1, 2, 0).contiguous()
    real = torch.as_tensor(lay.perm < lay.n, dtype=torch.float32)
    mask = real[:, None] * real[None, :]
    g = _gen(3000 + seed)
    weights = [BlockWeights.random(C, C, g) for _ in range(depth)]
    for W in weights:
        W.Wz = W.Wz * residual_scale
    far = plan.far.clone()
    iu = np.argwhere(np.triu(far.numpy(), 1))
    rng = np.random.default_rng(3100 + seed)
    k = max(1, int(round(spike_frac * len(iu))))
    pairs = iu[rng.choice(len(iu), k, replace=False)]
    n = lay.m * b
    spike = torch.zeros(n, n, C)
    for (u, v) in pairs:
        blk = torch.randn(b, b, C, generator=g)
        spike[u * b:(u + 1) * b, v * b:(v + 1) * b] = blk
        spike[v * b:(v + 1) * b, u * b:(u + 1) * b] = torch.randn(b, b, C, generator=g)
    spike = spike * mask[..., None]

    def inject(l, zz):
        if l == split:
            return zz + spike_amp * zz.std() * spike
        return zz

    return P3(lay, plan, far, zp, mask, weights, pairs, inject, b, split)


# ----------------------------------------------------------------------------------- P4
class P4:
    """3-index triangle attention data, generated lazily row by row (q_ij, k_ik, v_ik for fixed i).

    Vertices on an outerplanar chain x_j = j / N.
      bias b_jk = 2.5 exp(-|j-k| / 3) + L on the near band |j-k| <= near_w
                + 4.0 + L at n_spikes random keys per row j (sparse spikes),  L = log(max(N, 256) / 256)
                + 1.5 * (random 6-term cosine field of (x_j, x_k))  (smooth low-rank background)
      keys k_ik = kbar_i + sum_a c_ika e_ia (3 principal axes, std 1.0, 0.8, 0.6) + 0.12 N(0, I_d)
      queries q_ij = q_norm * (random unit direction);  values v_ik ~ N(0, I_dv).
    White noise: q, k, v ~ N(0, I) i.i.d. and b ~ N(0, 1.5^2) i.i.d.
    Row i is generated from its own key, so results do not depend on the chunking."""

    def __init__(self, N: int = 512, d: int = 32, dv: int = 32, seed: int = 0, white_noise: bool = False,
                 near_w: int = 8, n_spikes: int = 16, q_norm: float = 6.0):
        self.N, self.d, self.dv, self.seed = N, d, dv, seed
        self.white_noise, self.near_w, self.n_spikes, self.q_norm = white_noise, near_w, n_spikes, q_norm
        rng = np.random.default_rng(4000 + seed)
        if white_noise:
            self.bias = (1.5 * rng.standard_normal((N, N))).astype(np.float32)
            return
        x = np.arange(N) / N
        dist = np.abs(np.arange(N)[:, None] - np.arange(N)[None, :]).astype(np.float64)
        lift = np.log(max(N, 256) / 256.0)  # keeps the sea / fermion mass ratio independent of N
        bias = (2.5 * np.exp(-dist / 3.0) + lift) * (dist <= near_w)
        freqs = rng.standard_normal((6, 2)) * 3.0
        amps = rng.standard_normal(6) / 6 ** 0.5
        phase = rng.random(6) * 2 * np.pi
        for t in range(6):
            bias += 1.5 * amps[t] * np.cos(freqs[t, 0] * x[:, None] + freqs[t, 1] * x[None, :] + phase[t])
        cols = np.argsort(rng.random((N, N)), axis=1)[:, :n_spikes]
        np.add.at(bias, (np.repeat(np.arange(N), n_spikes), cols.ravel()), 4.0 + lift)
        self.bias = bias.astype(np.float32)
        self.kbar = (0.5 * rng.standard_normal((N, d))).astype(np.float32)
        self.axes = np.linalg.qr(rng.standard_normal((N, d, 3)))[0].astype(np.float32)

    @property
    def params(self) -> dict:
        return dict(N=self.N, d=self.d, dv=self.dv, seed=self.seed, white_noise=self.white_noise,
                    near_w=self.near_w, n_spikes=self.n_spikes, q_norm=self.q_norm)

    def rows(self, i0: int, i1: int):
        """q [n, N, d], k [n, N, d], v [n, N, dv] (mlx float32) for rows i0..i1-1."""
        import mlx.core as mx
        N, d, dv = self.N, self.d, self.dv
        qs, ks, vs = [], [], []
        for i in range(i0, i1):
            kq, kk, kv, kc = mx.random.split(mx.random.key(1_000_003 * (self.seed + 1) + i), 4)
            v = mx.random.normal((N, dv), key=kv)
            if self.white_noise:
                q = mx.random.normal((N, d), key=kq)
                k = mx.random.normal((N, d), key=kk)
            else:
                qd = mx.random.normal((N, d), key=kq)
                q = self.q_norm * qd / mx.linalg.norm(qd, axis=-1, keepdims=True)
                coef = mx.random.normal((N, 3), key=kc) * mx.array([1.0, 0.8, 0.6])
                k = (mx.array(self.kbar[i])[None] + coef @ mx.array(self.axes[i]).T
                     + 0.12 * mx.random.normal((N, d), key=kk))
            qs.append(q)
            ks.append(k)
            vs.append(v)
        return mx.stack(qs), mx.stack(ks), mx.stack(vs)


def p4_attention(N: int = 512, d: int = 32, dv: int = 32, seed: int = 0, white_noise: bool = False, **kw) -> P4:
    return P4(N, d, dv, seed, white_noise, **kw)


# ----------------------------------------------------------------------------------- P5
@dataclass
class P5:
    base: P3
    gamma: float
    n_recycle: int


def p5_recycle(N: int = 256, b: int = 32, C: int = 8, depth: int = 48, seed: int = 0, gamma: float = 0.1,
               n_recycle: int = 10, residual_scale: float = 0.1) -> P5:
    """Recycle loop on the P3 graph without the injection: Z^(tau+1) = Stack(Z_0 + gamma LN(Z^(tau))).
    ``residual_scale`` multiplies W_z of every block (the unscaled random stack is chaotic: the recycle
    map does not contract for any gamma >= 0.02, measured in RESULTS_V6.md)."""
    base = p3_stack(N, b, C, depth, seed, split=depth + 1, spike_frac=0.0, residual_scale=residual_scale)
    return P5(base, gamma, n_recycle)


def recycle_input(z0: torch.Tensor, z_prev: torch.Tensor | None, gamma: float, mask) -> torch.Tensor:
    if z_prev is None:
        return z0
    return z0 + gamma * layer_norm(z_prev) * mask[..., None]


# ----------------------------------------------------------------------------------- falsifier
def white_noise_operands(N: int = 512, C: int = 4, seed: int = 0):
    g = _gen(5000 + seed)
    return torch.randn(C, N, N, generator=g), torch.randn(C, N, N, generator=g)


__all__ = ["layer_norm", "BlockWeights", "gated_operands", "block_update", "run_stack", "P1", "p1_bosonic",
           "P2", "p2_cancellation", "P3", "p3_stack", "P4", "p4_attention", "P5", "p5_recycle",
           "recycle_input", "white_noise_operands", "P1_SPECTRUM"]
