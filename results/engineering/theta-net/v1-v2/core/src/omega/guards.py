# (c) 2026 Vlad-Andrei Pomirleanu
"""Local Apple memory limits for every measured process."""

import os
import resource
import sys
import threading
import time

LIMIT = 10_500_000_000
STOP = LIMIT - 1_000_000_000
CACHE = 2_000_000_000
WATCH = 0.005
_installed = False
high_water = 0


def install():
    global _installed
    if _installed or sys.platform != "darwin":
        return
    import mlx.core as a

    a.set_cache_limit(CACHE)
    a.set_memory_limit(STOP)

    def poll():
        global high_water
        while True:
            active = a.get_active_memory() + a.get_cache_memory()
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            high_water = max(high_water, rss + active)
            if high_water > STOP:
                os.write(2, f"Memory guard: active+cache={active}, rss={rss}\n".encode())
                os._exit(3)
            time.sleep(WATCH)

    threading.Thread(target=poll, daemon=True).start()
    _installed = True
