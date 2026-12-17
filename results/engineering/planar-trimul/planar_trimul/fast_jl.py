"""Stage 3: block-structured sketching operators Omega in R^{(M b) x s}.

Every operator acts on the last axis of a tensor X[..., M*b] and returns X @ Omega with
Omega = vstack_k(Omega_k), one independent b x s block per leaf cluster k.

* SRHT: Omega_k = sqrt(b/s) * D_k H_b S_k^T  (signs, normalized Walsh-Hadamard, column subsample)
* Gaussian: Omega_k entries N(0, 1/s)
* Rademacher: Omega_k entries +-1/sqrt(s)
"""
from __future__ import annotations

import math

import torch

KINDS = ("gaussian", "rademacher", "srht")


def fwht(x: torch.Tensor) -> torch.Tensor:
    """Orthonormal fast Walsh-Hadamard transform along the last axis (length a power of 2)."""
    n = x.shape[-1]
    if n & (n - 1):
        raise ValueError("FWHT length must be a power of two")
    lead = x.shape[:-1]
    h = 1
    y = x.reshape(-1, n)
    while h < n:
        y = y.view(-1, n // (2 * h), 2, h)
        a, c = y[:, :, 0, :], y[:, :, 1, :]
        y = torch.stack((a + c, a - c), dim=2)
        h *= 2
    return y.reshape(*lead, n) / math.sqrt(n)


class Sketch:
    def __init__(self, kind: str, m: int, b: int, s: int, seed: int = 0, device=None, dtype=torch.float32):
        if kind not in KINDS:
            raise ValueError(kind)
        self.kind, self.m, self.b, self.s = kind, m, b, s
        g = torch.Generator(device="cpu").manual_seed(seed)
        if kind == "gaussian":
            om = torch.randn(m * b, s, generator=g, dtype=torch.float64) / math.sqrt(s)
            self.omega = om.to(device=device, dtype=dtype)
        elif kind == "rademacher":
            om = (torch.randint(0, 2, (m * b, s), generator=g) * 2 - 1).double() / math.sqrt(s)
            self.omega = om.to(device=device, dtype=dtype)
        else:
            if b & (b - 1):
                raise ValueError("SRHT needs a power-of-two block size")
            if s > b:
                raise ValueError("SRHT subsample s must be <= b")
            self.signs = (torch.randint(0, 2, (m, b), generator=g) * 2 - 1).to(device=device, dtype=dtype)
            cols = torch.stack([torch.randperm(b, generator=g)[:s] for _ in range(m)])  # setup only
            self.cols = cols.to(device)
            self.scale = math.sqrt(b / s)
            self.omega = None

    def right(self, X: torch.Tensor) -> torch.Tensor:
        """X[..., M*b] @ Omega -> [..., s]."""
        if self.omega is not None:
            return X @ self.omega
        lead = X.shape[:-1]
        Xb = X.reshape(*lead, self.m, self.b) * self.signs
        H = fwht(Xb)  # [..., M, b]
        idx = self.cols.expand(*lead, self.m, self.s)
        sub = torch.gather(H, -1, idx)  # [..., M, s]
        return sub.sum(-2) * self.scale

    def left(self, X: torch.Tensor) -> torch.Tensor:
        """Omega^T X for X[..., M*b, ncols] -> [..., s, ncols], without transposing X."""
        if self.omega is not None:
            return self.omega.transpose(0, 1) @ X
        return self.right(X.transpose(-1, -2)).transpose(-1, -2)

    def matrix(self) -> torch.Tensor:
        if self.omega is not None:
            return self.omega
        eye = torch.eye(self.m * self.b, device=self.signs.device, dtype=self.signs.dtype)
        return self.right(eye)
