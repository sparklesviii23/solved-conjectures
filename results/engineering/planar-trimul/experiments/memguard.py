"""Hard memory guard for benchmark processes (MLX active + cached memory).

mx.set_memory_limit is only advisory, so a daemon thread polls the MLX active memory every few
milliseconds and terminates the process (exit code 3) before it can grow past ``limit_gb``.
The largest observed value is kept in ``GUARD.max_seen_gb``.
"""
from __future__ import annotations

import os
import sys
import threading
import time

import mlx.core as mx


class MemGuard:
    def __init__(self, limit_gb: float = 10.5, period_s: float = 0.005):
        self.limit = limit_gb * 2 ** 30
        self.period = period_s
        self.max_seen_gb = 0.0
        self._t = threading.Thread(target=self._loop, daemon=True)
        self._t.start()

    def _loop(self):
        while True:
            a = mx.get_active_memory() + mx.get_cache_memory()
            self.max_seen_gb = max(self.max_seen_gb, a / 2 ** 30)
            if a > self.limit:
                sys.stderr.write(f"\nMEMGUARD: active memory {a / 2 ** 30:.2f} GB > limit; terminating\n")
                sys.stderr.flush()
                os._exit(3)
            time.sleep(self.period)


GUARD = None


def install(limit_gb: float = 10.5) -> MemGuard:
    global GUARD
    if GUARD is None:
        GUARD = MemGuard(limit_gb)
        mx.set_memory_limit(int(limit_gb * 2 ** 30))
    return GUARD
