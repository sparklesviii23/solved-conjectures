"""Pillar 1: Minkowski light-cone lift and O(N) global mixing.

Lift x in R^D onto the null cone of R^{D+1,1}, metric g = diag(-1, +1, ..., +1):
    xi(x) = ((1 + |x|^2) / 2, (1 - |x|^2) / 2, x),   xi^T g xi = 0,
    -xi(x)^T g xi(y) = |x - y|^2 / 2   for all x, y.
Global mixing of a fiber (coordinates centred and divided by the radius of gyration r_g):
    scalar   s_i = (1/N) sum_j |x_i - x_j|^2 / 2 v_j = -xi_i^T g S,   S = (1/N) Xi^T V   ((D+2) x F)
    vector   dx_i = sum_h a_ih (x_i - c_h),   c_h = sum_j softmax_j(b_jh) x_j
The vector update is the gradient of the light-cone potential sum_j |x_i - x_j|^2 / 2 beta_jh; both
updates cost O(N D F), use no N x N array, and are E(D)-equivariant (the scalar is invariant).

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import mlx.core as mx
import mlx.nn as nn


def lift(X: mx.array) -> mx.array:
    """(..., N, D) -> (..., N, D + 2)."""
    r2 = (X * X).sum(-1, keepdims=True)
    return mx.concatenate([(1.0 + r2) / 2.0, (1.0 - r2) / 2.0, X], axis=-1)


def metric_diag(D: int) -> mx.array:
    return mx.concatenate([mx.array([-1.0]), mx.ones((D + 1,))])


def half_sq_dist(Xa: mx.array, Xb: mx.array) -> mx.array:
    """-xi_a^T g xi_b for all pairs: (..., Na, Nb); reference for the identity test (forms Na x Nb)."""
    g = metric_diag(Xa.shape[-1])
    return -(lift(Xa) * g) @ lift(Xb).swapaxes(-1, -2)


def normalise(X: mx.array):
    """Centre each fiber and divide by its radius of gyration (an invariant scale)."""
    Xc = X - X.mean(axis=-2, keepdims=True)
    rg = mx.sqrt((Xc * Xc).sum(-1).mean(-1, keepdims=True)[..., None] + 1e-8)
    return Xc / rg, rg


class LightConeMix(nn.Module):
    def __init__(self, d_f: int, heads: int = 4, step: float = 0.1):
        super().__init__()
        self.norm = nn.LayerNorm(d_f)
        self.val = nn.Linear(d_f, d_f)
        self.out = nn.Linear(d_f, d_f)
        self.att = nn.Linear(d_f, heads)
        self.amp = nn.Linear(d_f, heads)
        self.amp.weight = self.amp.weight * 0.1
        self.amp.bias = mx.zeros((heads,))
        self.step = mx.array(step)

    def __call__(self, g: mx.array, X: mx.array):
        """g (B, N, F), X (B, N, D) -> (dg, dX)."""
        B, N, D = X.shape
        gn = self.norm(g)
        Xn, rg = normalise(X)
        Xi = lift(Xn)                                        # (B, N, D + 2)
        S = Xi.swapaxes(-1, -2) @ self.val(gn) / N           # (B, D + 2, F)
        s = -(Xi * metric_diag(D)) @ S                        # (B, N, F): (1/N) sum_j |x_i - x_j|^2 / 2 v_j
        dg = self.out(s)
        w = mx.softmax(self.att(gn), axis=1)                 # (B, N, H) over j
        c = w.swapaxes(-1, -2) @ X                            # (B, H, D) weighted centroids
        a = mx.tanh(self.amp(gn)) * self.step                # (B, N, H)
        dX = (a.sum(-1, keepdims=True) * X) - a @ c          # sum_h a_ih (x_i - c_h)
        return dg, dX
