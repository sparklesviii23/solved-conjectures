# (c) 2026 Vlad-Andrei Pomirleanu
"""A check of the short final leaf for all legal streaming tile widths."""

import sys
from pilots import begin,record
from omega.runtime import setup
from certify_v2 import chain


def run(key,platform,orders,family="A",span=0):
    o=setup(platform)
    if not o.is_torch:
        o.xp.set_cache_limit(10000000 if platform=="mlx" and family=="R1" else 250000000)
        if family=="A" and max(orders)>65536:
            o.xp.set_cache_limit(10000000)
        if platform=="mlx" and family=="R1":
            o.xp.set_memory_limit(3000000000)
    results=[]
    for n in orders:
        result=chain(o,n,seed=1,family=family,span=span)
        for q in result["rows"]:
            err = max(q["relative"].items(),key=lambda x:x[1])
            print(platform,n,q["tile_rows"],sum(q["bits"].values()),err,flush=True)
        results.append(result)
    from omega import guards
    print("Combined high-water",guards.high_water,flush=True)
    record(key,dict(platform=platform,partial_leaf=results,family=family,combined=guards.high_water,
                    active=0 if o.is_torch else int(o.xp.get_peak_memory())))


if __name__=="__main__":
    begin()
    ribbon=sys.argv[3]=="R1"
    bounded=sys.argv[3]=="bounded"
    run(sys.argv[1],sys.argv[2],list(map(int,sys.argv[4 if ribbon or bounded else 3:])),
        "R1" if ribbon else "A",32768 if bounded else 0)

