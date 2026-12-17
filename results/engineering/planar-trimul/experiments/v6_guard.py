"""v6 run guards: the 5 ms 10.5 GB watchdog for MLX (memguard) plus a 5 ms process-RSS watchdog for
CPU torch / numpy work, and the < 8 GB pre-launch footprint estimator.

The RSS watchdog polls the peak resident set size (getrusage; bytes on macOS). The peak never
decreases, so exceeding the limit once terminates the process (exit code 4).
"""
from __future__ import annotations

import os
import resource
import sys
import threading
import time

import memguard

LIMIT_GB = 10.5
LAUNCH_GB = 8.0


class RSSGuard:
    def __init__(self, limit_gb: float = LIMIT_GB, period_s: float = 0.005):
        self.limit = limit_gb * 2 ** 30
        self.period = period_s
        self.max_seen_gb = 0.0
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            if sys.platform != "darwin":
                rss *= 1024
            self.max_seen_gb = max(self.max_seen_gb, rss / 2 ** 30)
            if rss > self.limit:
                sys.stderr.write(f"\nRSSGUARD: peak RSS {rss / 2 ** 30:.2f} GB > limit; terminating\n")
                sys.stderr.flush()
                os._exit(4)
            time.sleep(self.period)


_RSS = None


def install(limit_gb: float = LIMIT_GB):
    global _RSS
    g = memguard.install(limit_gb)
    if _RSS is None:
        _RSS = RSSGuard(limit_gb)
    return g, _RSS


def check_footprint(est_bytes: float, what: str):
    """Refuse to launch a configuration whose estimated footprint reaches 8 GB."""
    gb = est_bytes / 2 ** 30
    if gb >= LAUNCH_GB:
        raise MemoryError(f"{what}: estimated {gb:.2f} GB >= {LAUNCH_GB} GB launch limit; not launched")
    return gb


def peaks() -> dict:
    return dict(mlx_peak_gb=memguard.GUARD.max_seen_gb if memguard.GUARD else None,
                rss_peak_gb=_RSS.max_seen_gb if _RSS else None)
