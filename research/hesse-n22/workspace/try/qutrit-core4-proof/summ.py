import json, sys, glob
for f in sorted(glob.glob("joint_*.json")):
    d = json.load(open(f)); by = {}
    for r in d: by.setdefault(r["n"], []).append(r)
    print(f, len(d), "runs")
    for n in sorted(by):
        b = max(by[n], key=lambda r: r["r"]); print("   n %d: runs %d, pass %d | max r %.6f v_crit %.5f rho %+.4f | seed %s | c %s" % (n, len(by[n]), sum(r["r"] <= 1/12 + 1e-9 for r in by[n]), b["r"], 1 - 3*b["r"], 12*b["r"] - 1, b["seed"], [round(x, 3) for x in b["c"]]))
