# (c) 2026 Vlad-Andrei Pomirleanu
"""Exact and finite-band stack grammars on four observed symbols."""

from ctypes import CDLL, c_int, c_void_p, c_double
from pathlib import Path
from dataclasses import dataclass
import numpy as np

LIB = CDLL(str(Path(__file__).resolve().parents[2] / "native/partition.dylib"))
RUN = LIB.partition
RUN.argtypes = [c_int, c_int, c_void_p, c_void_p, c_double, c_double, c_void_p, c_void_p, c_void_p]
RUN.restype = c_int
WEIGHTS = np.array(
    [[0, 0, 0, 1.65], [0, 0, 3.10, 0], [0, 3.10, 0, 0.88], [1.65, 0, 0.88, 0]], np.float64
)
INIT = 0.055
STACK = 2.8
BAND = 96


@dataclass
class Partition:
    p: np.ndarray
    open: np.ndarray
    mates: np.ndarray
    log_z: float
    log_mode: float
    banded: bool

    @property
    def pairs(self):
        i = np.flatnonzero(self.mates > np.arange(len(self.mates)))
        return np.column_stack((i, self.mates[i])).astype(np.int32)

    def entries(self, i, j):
        if not self.banded:
            return self.p[i, j]
        gap = np.abs(i - j)
        return self.p[np.minimum(i, j), np.minimum(gap, self.p.shape[1] - 1)] * (
            gap < self.p.shape[1]
        )


def _inside(symbols, weights=WEIGHTS, init=INIT, stack=STACK, band=BAND):
    x = np.ascontiguousarray(symbols, dtype=np.uint8)
    n = len(x)
    if x.ndim != 1 or n < 1 or x.max() > 3 or n > 1000000:
        raise ValueError("Four symbols required")
    w = np.ascontiguousarray(weights, np.float64)
    if w.shape != (4, 4) or np.any(w < 0) or not np.isfinite(w).all():
        raise ValueError("Invalid pair weights")
    width = n if n <= 300 else min(band, n)
    if not 0 < width <= 300:
        raise ValueError("Band width")
    q = np.empty((n, width), np.float32)
    pair = np.empty(n, np.int32)
    logs = np.empty(2)
    if RUN(
        n,
        width,
        x.ctypes.data,
        w.ctypes.data,
        init,
        stack,
        q.ctypes.data,
        pair.ctypes.data,
        logs.ctypes.data,
    ):
        raise ArithmeticError("Invalid partition")
    total = q.sum(1)
    if n > 300:
        for j in range(1, width):
            total[j:] += q[:-j, j]
    if total.max() > 1.00001 or q.min() < 0 or not np.isfinite(logs).all():
        raise ArithmeticError("Invalid derivative")
    return Partition(q, np.maximum(1.0 - total, 0.0), pair, float(logs[0]), float(logs[1]), n > 300)


import threading, gc

_MUTEX = threading.Lock()


def inside(symbols, weights=WEIGHTS, init=INIT, stack=STACK, band=BAND):
    with _MUTEX:
        before = gc.isenabled()
        if before:
            gc.disable()
        try:
            return _inside(symbols, weights, init, stack, band)
        finally:
            if before:
                gc.enable()
