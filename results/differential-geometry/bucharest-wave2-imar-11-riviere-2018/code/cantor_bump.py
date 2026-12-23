"""Explicit C^{1,1} function F on R^2 (C^infinity off the Cantor dust E) with F = f and grad F = 0 on E.

Construction (see explicit_construction.md):
  E: Cantor dust in [0,1]^2. Stage-k squares have side lam^k; the children of a stage-(k-1) square
     with lower-left corner C and side s = lam^(k-1) have corners C + (s/M)(i, j), i, j in {0..M-1},
     side s*lam, label a = i + M*j in {0..N-1}, N = M^2.  Requires 0 < lam < 1/M (so lam < 1/2).
  g_k = lam^(k-1) * (1/M - lam)   (sup-norm gap between sibling stage-k squares)
  r2 = 0.45, r1 = r2/2, w_k = (r2 - r1) g_k
  S(t) = 1/(1 + exp(1/t - 1/(1-t))) on (0,1), S = 0 for t <= 0, S = 1 for t >= 1   (C^infinity)
  p_{[a,b],k}(t) = S((t - a + r2 g_k)/w_k) * S((b + r2 g_k - t)/w_k)
       = 1 on [a - r1 g_k, b + r1 g_k], = 0 outside (a - r2 g_k, b + r2 g_k)
  beta_Q(x) = p_{[c1, c1+lam^k],k}(x1) * p_{[c2, c2+lam^k],k}(x2)
  F(x) = sum_{k>=1} sum_{stage-k squares Q} a(Q) lam^(2k) beta_Q(x)

At every x at most one stage-k square has x in the support of beta_Q, and that square is a child of the
stage-(k-1) square with the same property; the evaluator descends the tree accordingly.
"""
import numpy as np

R2 = 0.45
R1 = R2 / 2


def smoothstep(t):
    """S, S', S'' of S(t) = 1/(1+exp(1/t - 1/(1-t))) (0 for t<=0, 1 for t>=1)."""
    t = np.asarray(t, dtype=float)
    S = np.where(t >= 1.0, 1.0, 0.0)
    S1 = np.zeros_like(t)
    S2 = np.zeros_like(t)
    m = (t > 0) & (t < 1)
    if np.any(m):
        tt = t[m]
        q = 1.0 / tt - 1.0 / (1.0 - tt)
        with np.errstate(over="ignore", under="ignore"):
            eq = np.exp(-np.abs(q))
            sig = np.where(q > 0, eq / (1.0 + eq), 1.0 / (1.0 + eq))  # sigma(-q) = 1/(1+e^q)
            P = 1.0 / tt**2 + 1.0 / (1.0 - tt) ** 2
            ds = sig * (1.0 - sig)
            S[m] = sig
            S1[m] = ds * P
            S2[m] = (1.0 - 2.0 * sig) * ds * P * P + ds * (-2.0 / tt**3 + 2.0 / (1.0 - tt) ** 3)
    return S, S1, S2


def smoothstep_constants(n=2_000_001):
    t = np.linspace(0.0, 1.0, n)
    _, s1, s2 = smoothstep(t)
    return float(np.max(np.abs(s1))), float(np.max(np.abs(s2)))


def plateau(t, a, b, g):
    """1-D plateau p, p', p'' for interval [a,b] and gap scale g (arrays a, b, g broadcast with t)."""
    w = (R2 - R1) * g
    tl = (t - a + R2 * g) / w
    tr = (b + R2 * g - t) / w
    SL, SL1, SL2 = smoothstep(tl)
    SR, SR1, SR2 = smoothstep(tr)
    p = SL * SR
    p1 = (SL1 * SR - SL * SR1) / w
    p2 = (SL2 * SR - 2.0 * SL1 * SR1 + SL * SR2) / w**2
    return p, p1, p2


class CantorBump:
    def __init__(self, M, lam):
        assert M >= 2 and 0 < lam < 1.0 / M
        self.M, self.lam, self.N = M, lam, M * M

    def gap(self, k):
        return self.lam ** (k - 1) * (1.0 / self.M - self.lam)

    def evaluate(self, x, K, return_stage=False):
        """F_K, grad F_K (n,2), Hessian F_K (n,2,2) at points x (n,2). F_K = sum over stages k<=K."""
        x = np.atleast_2d(np.asarray(x, dtype=float))
        n = x.shape[0]
        M, lam = self.M, self.lam
        F = np.zeros(n)
        G = np.zeros((n, 2))
        H = np.zeros((n, 2, 2))
        stage_active = np.zeros(n, dtype=int)  # stage of the (unique) non-locally-constant term, 0 if none
        C = np.zeros((n, 2))  # corner of current parent square
        alive = np.ones(n, dtype=bool)
        for k in range(1, K + 1):
            s = lam ** (k - 1)
            side = s * lam
            pitch = s / M
            g = self.gap(k)
            idx = np.clip(np.rint((x - C - side / 2) / pitch), 0, M - 1)
            Cc = C + pitch * idx
            a = idx[:, 0] + M * idx[:, 1]
            p_1, d_1, dd_1 = plateau(x[:, 0], Cc[:, 0], Cc[:, 0] + side, g)
            p_2, d_2, dd_2 = plateau(x[:, 1], Cc[:, 1], Cc[:, 1] + side, g)
            beta = p_1 * p_2
            coef = np.where(alive, a * lam ** (2 * k), 0.0)
            F += coef * beta
            G[:, 0] += coef * d_1 * p_2
            G[:, 1] += coef * p_1 * d_2
            H[:, 0, 0] += coef * dd_1 * p_2
            H[:, 1, 1] += coef * p_1 * dd_2
            H[:, 0, 1] += coef * d_1 * d_2
            H[:, 1, 0] += coef * d_1 * d_2
            trans = alive & (beta > 0) & (beta < 1)
            stage_active = np.where(trans & (stage_active == 0), k, stage_active)
            alive = alive & (beta > 0)
            C = Cc
        if return_stage:
            return F, G, H, stage_active
        return F, G, H

    def analytic_bounds(self):
        """sup|F|, sup|grad F|, sup||D^2 F||_op (valid for every truncation and for the limit)."""
        S1, S2 = smoothstep_constants()
        M, lam, N = self.M, self.lam, self.N
        gm = 1.0 / M - lam
        w1 = (R2 - R1) * gm  # w_k = w1 lam^(k-1)
        fmax = (N - 1) * lam**2 / (1 - lam**2)
        grad = (N - 1) * lam**2 * np.sqrt(2.0) * S1 / w1  # k = 1 is the largest
        hess = (N - 1) * lam**2 * (S2 + S1**2) / w1**2  # identical for every k
        return dict(S1=S1, S2=S2, fmax=fmax, grad=grad, hess=hess)

    # Cantor points --------------------------------------------------------------------
    def point_from_digits(self, digits):
        """Point of E with the given finite digit array (n, k) followed by zeros (lower-left corners)."""
        digits = np.atleast_2d(digits)
        M, lam = self.M, self.lam
        x = np.zeros((digits.shape[0], 2))
        for k in range(digits.shape[1]):
            pitch = lam**k / M
            a = digits[:, k]
            x[:, 0] += pitch * (a % M)
            x[:, 1] += pitch * (a // M)
        return x

    def f_from_digits(self, digits):
        digits = np.atleast_2d(digits)
        lam = self.lam
        return sum(digits[:, k] * lam ** (2 * (k + 1)) for k in range(digits.shape[1]))
