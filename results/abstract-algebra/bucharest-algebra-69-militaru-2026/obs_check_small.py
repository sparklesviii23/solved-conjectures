"""Decide the criterion for every group of order <= 32 (library smallgroups_le32.json),
for racks and for quandles; for every positive answer build the witness rack X_S
and recount |Aut(X_S)| by brute force.
Usage: python -I obs_check_small.py [maxorder]"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import library

maxo = int(sys.argv[1]) if len(sys.argv) > 1 else 32
rows = []
for (n, k, G) in library(maxo):
    if G.is_abelian():
        rows.append(dict(order=n, idx=k, abelian=True, rack=True, quandle=True))
        continue
    t0 = time.time()
    auts = automorphisms(G)
    res = {}
    for q in (False, True):
        v, w, info, TD = decide(G, quandle_only=q, auts=auts)
        rec = dict(verdict=v, reason=info.get("reason"), out=info["out"])
        if v:
            S = witness_set(TD, *w)
            pts, op = build_rack(TD, S)
            assert is_rack(op) or len(op) > 60
            if q:
                assert all(op[x][x] == x for x in range(len(op)))
            cnt = rack_automorphisms(op, cap=2 * G.n + 1) if len(op) <= int(os.environ.get("MAXPTS", "60")) else None
            rec.update(size=len(op), aut_count=cnt)
            if cnt is not None:
                assert cnt == G.n, (n, k, q, cnt)
        res["quandle" if q else "rack"] = rec
    Z = len(TD.Z)
    row = dict(order=n, idx=k, abelian=False, Z=Z, out=res["rack"]["out"], rack=res["rack"]["verdict"],
               quandle=res["quandle"]["verdict"], detail=res, sec=round(time.time() - t0, 2))
    rows.append(row)
    print(n, k, "Z=%d" % Z, "Out=%d" % row["out"], "rack" if row["rack"] else "NO-rack", "quandle" if row["quandle"] else "NO-quandle",
          res["rack"].get("reason") or "", res["rack"].get("size"), res["rack"].get("aut_count"), res["quandle"].get("size"), res["quandle"].get("aut_count"), row["sec"], flush=True)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "obs_small_results.json"), "w"), indent=0)
