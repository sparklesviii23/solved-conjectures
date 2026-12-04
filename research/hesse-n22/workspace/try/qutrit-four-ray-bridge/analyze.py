"""FLOAT summaries of Stage 1 outputs.  python analyze.py OUTDIR"""
import json, sys, os, collections
from itertools import combinations
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bridge as B  # noqa: E402

out = sys.argv[1]


def load(name):
    p = os.path.join(out, name)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def rays(r):
    return B.normalize(np.array(r["rays"][0]) + 1j * np.array(r["rays"][1]))


def geometry(R):
    G = np.abs(R @ R.conj().T) ** 2
    k, w = B.kappa_star(R, return_w=True)
    dets = {T: abs(np.linalg.det(R[list(T)].T)) ** 2 for T in combinations(range(len(R)), 3)}
    return G, k, w, dets


def q2():
    R = load("q2.jsonl") + load("q2_polish.jsonl")
    for sub, fname in ((4, "q2"), (5, "q2_5")):
        RR = [r for r in (R if sub == 4 else load("q2_5.jsonl") + load("q2_5_polish.jsonl")) if r.get("sub", 4) == sub]
        if not RR: continue
        d = collections.defaultdict(list)
        for r in RR: d[r["kappa"]].append(r)
        print(f"\n== Q2 single {sub}-ray sets: min eps over starts (float) ==")
        print("kappa | starts | min eps | median | fails(<-1e-6) | best seed | vis(best)")
        for k in sorted(d):
            rs = d[k]; b = min(rs, key=lambda r: r["value"]); vals = sorted(r["value"] for r in rs)
            Rb = rays(b)
            v = B.vis_lock(Rb, steps=20)
            print(f"{k:.4f} | {len(rs)} | {b['value']:+.6f} | {vals[len(vals)//2]:+.6f} | "
                  f"{sum(x < -1e-6 for x in vals)} | {b['seed']}#{b['idx']} | {v:.5f}")
            if sub == 4 and k >= 2.99:
                G, kk, w, dets = geometry(Rb)
                print("   kappa*=%.5f w=%s" % (kk, np.round(w, 4)))
                print("   |<qi,qj>|^2 =", np.round(G, 4).tolist())
                print("   triple dets D_T =", {T: round(v_, 4) for T, v_ in dets.items()})


def q3():
    for name in ("q3.jsonl", "q3_5.jsonl"):
        R = load(name)
        if not R: continue
        print(f"\n== {name}: max over frames of min-subset kappa* (float) ==")
        for fam in ("9p", "7k"):
            rs = [r for r in R if r["family"] == fam]
            if not rs: continue
            b = max(rs, key=lambda r: r["value"])
            print(f"{fam}: starts {len(rs)} best {b['value']:.6f} seed {b['seed']}#{b['idx']}  "
                  f"top5 {[round(x, 5) for x in sorted((r['value'] for r in rs), reverse=True)[:5]]}")


def q1():
    R = load("q1.jsonl") + load("q1_polish.jsonl")
    if not R: return
    print("\n== Q1: min over frames of max_{|F|=4} eps4(F) (float) ==")
    for fam in ("7k", "9p"):
        rs = [r for r in R if r["family"] == fam]
        if not rs: continue
        b = min(rs, key=lambda r: r["value"]); vals = sorted(r["value"] for r in rs)
        print(f"{fam}: starts {len(rs)} floor {b['value']:+.6f} seed {b['seed']}#{b['idx']} "
              f"lowest5 {[round(x, 6) for x in vals[:5]]} negatives {sum(x < 0 for x in vals)}")
        Rb = rays(b); k = B.kappa_star(Rb)
        npass = sum(v > 1e-8 for v in b["vals"].values())
        print(f"   best frame kappa*={k:.5f}  passing 4-subsets {npass}/{len(b['vals'])}")


if __name__ == "__main__":
    q2(); q3(); q1()
