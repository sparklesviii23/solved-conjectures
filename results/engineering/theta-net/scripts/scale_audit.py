# (c) 2026 Vlad-Andrei Pomirleanu
"""Retain the complete development clocks for all graph and planted ribbon orders."""

from pathlib import Path
import sys
from pilots import begin,record
from register import ORDERS,RIBBONS,THETA,criteria
from inputs import read
from records import require,check_prediction,receipt,scale_row,ribbon_row,slopes


def reconstruct(records,setup):
    from words import planted
    from theta.partition import inside
    require(set(records)=={f"scale_{q}" for q in ORDERS}|{f"ribbon_{q}" for q in RIBBONS})
    lower = 0
    curves = {}
    for job,item in sorted(records.items(),key=lambda z:z[1]["receipt"]["start_ns"]):
        lower = receipt(item,job,None,setup,lower)
        if job.startswith("scale_"):
            curves[str(item["n"])] = scale_row(item,job,setup)
        else:
            p = inside(planted(item["n"])["feats"].argmax(1))
            require(int(p.mates[0])==item["topology"]["span"],"Ladder endpoint")
            require(item["details"]==[item["details"][0]]*setup["checks_per_point"],"Four-sheet repeat")
    return curves


def run(key,path):
    setup = criteria()
    records = {}
    geometry = {}
    for family,orders in (("scale",ORDERS),("ribbon",RIBBONS)):
        for n in orders:
            job = f"{family}_{n}"
            folder = path/job
            item = read(folder/"result.json")
            records[job] = item
            require(item["lock"] is None and item["status"]=="complete")
            pred = check_prediction(item,folder)
            if family=="ribbon":
                geometry[str(n)] = ribbon_row(item,job,setup,pred)
    chart = reconstruct(records,setup)
    slopes_ = slopes({THETA:chart},setup["slope_min"])[THETA]
    print(chart["32768"],slopes_,flush=True)
    record(key,dict(development_scaling=records,curves=chart,slopes=slopes_,ribbons=geometry))


if __name__=="__main__":
    begin()
    run(sys.argv[1],Path(sys.argv[2]))

