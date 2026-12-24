"""The Out-obstruction examples (obstruction.md, Section 5):
  P = C3^2:Q8 (Frobenius group of order 72): criterion fails;
  P x C5, P x C7: criterion holds (witness rack built, Aut recounted);
  F_p^2:Q8 for p = 5, 7.
Usage: python -I obs_order72.py"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import *

def report(G, check=True, maxpts=400):
    t = time.time()
    v, w, info, TD = decide(G)
    Om = [t_ for t_ in range(len(TD.types)) if TD.admissible[t_] and TD.Zin[t_]]
    # orbit structure of Out on Omega
    orbs = set()
    for x in Om:
        orbs.add(frozenset(p[x] for p in TD.Gamma))
    print(G.name, "|G|=%d |Z|=%d |Out|=%d admissible=%d |Omega|=%d Out-orbit sizes on Omega=%s"
          % (G.n, len(TD.Z), TD.n_out, sum(TD.admissible), len(Om), sorted(len(o) for o in orbs)), flush=True)
    print("   verdict:", v, info.get("reason", ""), "witness:", w, round(time.time() - t, 1), "s", flush=True)
    if v and check:
        S = witness_set(TD, *w)
        pts, op = build_rack(TD, S)
        print("   witness rack: %d points, quandle=%s" % (len(op), all(op[x][x] == x for x in range(len(op)))), flush=True)
        if len(op) <= maxpts:
            print("   is_rack:", is_rack(op) if len(op) <= 120 else "skipped (size)", " |Aut| by brute force:", rack_automorphisms(op, cap=2 * G.n + 1), flush=True)
    return v, TD

P = C3sq_Q8()
v, TD = report(P)
for (i, c), adm, ct in zip(TD.types, TD.admissible, TD.classtype):
    if adm:
        print("   admissible type: |H|=%d, ord(c)=%d, class type=%s" % (len(TD.subs[i]), P.order(c), ct))
for q in (5, 7):
    G = direct_product(P, cyclic(q), "C3^2:Q8 x C%d" % q)
    report(G)
for p in (5, 7):
    G, _ = mat_group(q8_in_sl2(p), p)
    G.name = "F%d^2:Q8" % p
    report(G, check=(p == 5))
