# (c) 2026 Vlad-Andrei Pomirleanu
"""Charge shared Metal buffers at full size in addition to resident host pages."""
import ctypes
import os
import resource
import sys
import threading
import time
import sitecustomize

LIMIT=9_000_000_000
STOP=8_925_000_000
CACHE=100_000_000
WATCH=.002
_installed=False
high_water=active_peak=checks=0
_reserved=max(0,int(os.environ.get("SCHUR_PARENT","0")))
_native=None
_mx=None
_extra=None
_interval=None
def begin():
    global _interval
    _interval=[0,0]
    charge()
def current():
    charge()
    return tuple(_interval)
def charge():
    global high_water,active_peak,checks
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=="darwin" else 1024)
    native=int(_native()) if _native else 0
    active=native+_reserved+(int(_mx.get_active_memory()+_mx.get_cache_memory()) if _mx else 0)
    if _extra: active+=int(_extra())
    active_peak=max(active_peak,active)
    high_water=max(high_water,rss+active)
    checks+=1
    if _interval is not None:
        _interval[0]=max(_interval[0],active)
        _interval[1]=max(_interval[1],rss+active)
    if rss+active>=STOP:
        os.write(2,f"Memory guard. RSS {rss}, device {active}\n".encode())
        os._exit(79)
    return int(rss),active

def reserve(bytes_needed):
    if bytes_needed<0 or sum(charge())+int(bytes_needed)>=STOP:
        raise MemoryError("Insufficient bounded workspace")

def native_counter(fn):
    global _native
    _native=fn

def receipt():
    rss,dev=charge()
    if not _installed or sitecustomize.ATTEMPTS:
        raise RuntimeError("Execution boundary")
    return dict(author="(c) 2026 Vlad-Andrei Pomirleanu",rss_peak=rss,active_with_cache_peak=active_peak,
                combined_peak=high_water,watch_seconds=WATCH,checks=checks,limit=LIMIT,stop=STOP,
                denied=len(sitecustomize.ATTEMPTS),offline=sitecustomize.ACTIVE,charge_usd=0)

def install():
    global _installed,_mx
    if _installed: return
    if not sitecustomize.ACTIVE: raise RuntimeError("Offline guard required")
    _installed=True
    if sys.platform=="darwin" and os.environ.get("SCHUR_METAL","1")=="1":
        import mlx.core as a
        _mx=a
        a.set_cache_limit(CACHE)
        a.set_memory_limit(3_870_000_000)
    def watch():
        while True:
            charge()
            time.sleep(WATCH)
    charge()
    threading.Thread(target=watch,daemon=True).start()
