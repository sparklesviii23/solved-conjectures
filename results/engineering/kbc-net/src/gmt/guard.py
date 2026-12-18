"""Run guards for every GMT-Net process.

1. A 5 ms watchdog thread on MLX memory (active + cache). The process terminates (exit code 3)
   before the sum passes ``LIMIT_GB`` (10.5 GB).
2. A 5 ms watchdog thread on the peak resident set size of the process (exit code 4), for the
   numpy / scipy work that MLX does not count.
3. A pre-launch footprint estimator: a configuration whose estimate reaches ``LAUNCH_GB`` (8.0 GB)
   is not launched.
4. ``finite``: the assertion ``mx.all(mx.isfinite(x))`` for every forward output, gradient and
   benchmark output.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import os
import resource
import sys
import threading
import time

import mlx.core as mx

LIMIT_GB = 10.5
LAUNCH_GB = 8.0
PERIOD_S = 0.005
CACHE_GB = 2.0      # MLX buffer cache cap (the watchdog counts active + cache)


class _Watchdog:
    def __init__(self, read, limit_gb: float, code: int, name: str):
        self.read, self.limit, self.code, self.name = read, limit_gb * 2 ** 30, code, name
        self.max_seen_gb = 0.0
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            v = self.read()
            self.max_seen_gb = max(self.max_seen_gb, v / 2 ** 30)
            if v > self.limit:
                sys.stderr.write(f"\n{self.name}: {v / 2 ** 30:.2f} GB > {self.limit / 2 ** 30:.1f} GB; terminating\n")
                sys.stderr.flush()
                os._exit(self.code)
            time.sleep(PERIOD_S)


def _mlx_bytes():
    return mx.get_active_memory() + mx.get_cache_memory()


def _rss_bytes():
    r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return r if sys.platform == "darwin" else r * 1024


MLX_GUARD = None
RSS_GUARD = None


def install(limit_gb: float = LIMIT_GB):
    """Start both watchdogs (once per process) and set the MLX memory limit."""
    global MLX_GUARD, RSS_GUARD
    if MLX_GUARD is None:
        mx.set_memory_limit(int(limit_gb * 2 ** 30))
        mx.set_cache_limit(int(CACHE_GB * 2 ** 30))
        MLX_GUARD = _Watchdog(_mlx_bytes, limit_gb, 3, "MEMGUARD (MLX active + cache)")
        RSS_GUARD = _Watchdog(_rss_bytes, limit_gb, 4, "RSSGUARD (peak RSS)")
    return MLX_GUARD, RSS_GUARD


def fits(est_bytes: float) -> bool:
    return est_bytes / 2 ** 30 < LAUNCH_GB


def check_footprint(est_bytes: float, what: str) -> float:
    gb = est_bytes / 2 ** 30
    if gb >= LAUNCH_GB:
        raise MemoryError(f"{what}: estimated {gb:.2f} GB >= {LAUNCH_GB} GB launch limit; not launched")
    return gb


def finite(*arrays, what: str = "output"):
    for a in arrays:
        if isinstance(a, (list, tuple)):
            finite(*a, what=what)
            continue
        if isinstance(a, dict):
            finite(*a.values(), what=what)
            continue
        ok = mx.all(mx.isfinite(a)).item()
        assert ok, f"non-finite values in {what}"


def peaks() -> dict:
    return dict(mlx_peak_gb=MLX_GUARD.max_seen_gb if MLX_GUARD else None,
                rss_peak_gb=RSS_GUARD.max_seen_gb if RSS_GUARD else None)
