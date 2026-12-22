# (c) 2026 Vlad-Andrei Pomirleanu
"""Conservative workspace and process accounting."""
import os,time,threading,resource,sys,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CREDIT="(c) 2026 Vlad-Andrei Pomirleanu"
GB=10**9
DISK=350000000
FLOOR=(31*1024**3+4)//5
CACHE=0
RAM=9000000000
peak_disk=peak_cache=peak_mem=0
min_free=2**63-1
seen=False
def footprint(path):
    n=0
    for d,_,files in os.walk(path):
        n+=4096
        for f in files:
            try:info=os.lstat(os.path.join(d,f))
            except FileNotFoundError:continue
            n+=max(info.st_size,info.st_blocks*512)
    return n
def space(extra=0,incoming=0):
    global min_free,peak_disk,peak_cache
    free=shutil.disk_usage("/System/Volumes/Data").free
    min_free=min(min_free,free)
    used=footprint(ROOT);size=footprint(ROOT/'data')
    peak_disk=max(peak_disk,used)
    peak_cache=max(peak_cache,size)
    if free-extra<FLOOR or used+extra>DISK-12582912 or size+incoming>CACHE:
        raise OSError(f"Storage boundary {used} {size} {free} {extra} {incoming}")
    return min(DISK-used-12582912,free-FLOOR)
def guard(active=0):
    global peak_mem
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=="darwin" else 1024)
    peak_mem=max(peak_mem,rss+int(active))
    if peak_mem>=RAM-25000000:raise MemoryError("Resident plus device boundary")
    return rss
def start():
    global seen
    if seen:return
    seen=True
    space();guard()
    def work():
        step=0
        while True:
            time.sleep(.025)
            try:
                guard()
                if not step%12:space()
            except (OSError,MemoryError):
                os.write(2,b"Resource guard stopped this calculation\n")
                os._exit(96)
            step+=1
    threading.Thread(target=work,daemon=True).start()
def record():
    space();guard()
    return dict(author=CREDIT,workspace=peak_disk,data=peak_cache,free=min_free,resident=peak_mem)
