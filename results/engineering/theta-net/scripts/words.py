# (c) 2026 Vlad-Andrei Pomirleanu
"""Deterministic words with two antiparallel stacks adjacent on one strand."""

import numpy as np


def planted(n,seed=42):
    if n < 300:
        raise ValueError("Insufficient order")
    rng = np.random.default_rng(seed)
    x = rng.integers(0,4,n,dtype=np.uint8)
    m = n-54
    x[m-18:m] = 3-x[:18][::-1]
    x[-15:] = 3-x[m:m+15][::-1]
    return dict(N=n,feats=np.eye(4,dtype=np.float32)[x])
