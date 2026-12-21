# (c) 2026 Vlad-Andrei Pomirleanu
"""Exact and finite-band stack grammars on four observed symbols."""

from ctypes import CDLL, c_int, c_void_p, c_double
from pathlib import Path
from dataclasses import dataclass
import numpy as np

LIB = CDLL(str(Path(__file__).resolve().parents[2] / "native/partition.dylib"))
CORRIDOR = CDLL(str(Path(__file__).resolve().parents[2] / "native/corridor.dylib"))
RUN = LIB.partition
RUN.argtypes = [c_int, c_int, c_void_p, c_void_p, c_double, c_double, c_void_p, c_void_p, c_void_p]
RUN.restype = c_int
FUNNEL = CORRIDOR.corridor_v2
FUNNEL.argtypes = RUN.argtypes + [c_void_p] * 3
FUNNEL.restype = c_int
BOUNDARY=CORRIDOR.corridor3
BOUNDARY.argtypes=FUNNEL.argtypes+[c_void_p]
BOUNDARY.restype=c_int
REFERENCE = CORRIDOR.corridor_reference
REFERENCE.argtypes = FUNNEL.argtypes
REFERENCE.restype = c_int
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
    far: np.ndarray | None = None
    mass: np.ndarray | None = None
    statistics: tuple = ()

    @property
    def pairs(self):
        i = np.flatnonzero(self.mates > np.arange(len(self.mates)))
        return np.column_stack((i, self.mates[i])).astype(np.int32)

    def entries(self, i, j):
        if not self.banded:
            return self.p[i, j]
        gap = np.abs(i - j)
        local = self.p[np.minimum(i, j), np.minimum(gap, self.p.shape[1] - 1)] * (
            gap < self.p.shape[1]
        )
        return local if self.far is None else local + (self.far[i] == j) * self.mass[i]


def _inside(symbols, weights=WEIGHTS, init=INIT, stack=STACK, band=BAND, reference=False, hankel=None):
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
    far = mass = None
    stats = ()
    extra = ()
    method = RUN
    if n > 300 and width == 96:
        method = REFERENCE if reference else FUNNEL
        far = np.empty(n, np.int32)
        mass = np.empty(n, "f")
        stats = np.empty(3, np.int32)
        extra = (far.ctypes.data, mass.ctypes.data, stats.ctypes.data)
    if hankel is not None:
        h=np.require(hankel,"d",["C"])
        if h.shape!=(2*n-1,) or method!=FUNNEL:raise ValueError("Corridor extent")
        method=BOUNDARY
        extra=(*extra,h.ctypes.data)
    if method(
        n,
        width,
        x.ctypes.data,
        w.ctypes.data,
        init,
        stack,
        q.ctypes.data,
        pair.ctypes.data,
        logs.ctypes.data,
        *extra,
    ):
        raise ArithmeticError("Invalid partition")
    total = q.sum(1)
    if mass is not None:
        total += mass
    if n > 300:
        for j in range(1, width):
            total[j:] += q[:-j, j]
    if total.max() > 1.00001 or q.min() < 0 or not np.isfinite(logs).all():
        raise ArithmeticError("Invalid derivative")
    return Partition(q, np.maximum(1.0 - total, 0.0), pair, float(logs[0]), float(logs[1]), n > 300, far, mass, tuple(map(int, stats)))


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
