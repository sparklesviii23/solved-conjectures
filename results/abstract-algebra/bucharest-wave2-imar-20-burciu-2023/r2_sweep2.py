"""Round-2 sweep, final form (answer_r2.md, Section 6).  For NLO <= N < NHI and every type of rank <= R
of a simple perfect integral modular category allowed by Lemma A, apply in order:
  Tests B, E (round 1), Tests F, J (r2_joint.py), and on what is left Tests G and H (r2_lib.py).
A test that reaches a state cap is INCONCLUSIVE and never excludes.  Prints the verdict for every type passing B and E, survivors, and per-N counts.
Usage: python -I r2_sweep2.py NLO NHI R"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_lib import types_capped, test_BE, test_G, test_H, fmt
from r2_joint import test_FJ
lo, hi, R = map(int, sys.argv[1:4])


def powerful(N):
    p, n = 2, N
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p; e += 1
            if e == 1:
                return False
        p += 1
    return n == 1

T0 = time.time()
tot = c1 = c2 = c3 = 0
for N in range(lo, hi):
    ts = types_capped(N, R)
    if not ts:
        continue
    k1 = k2 = k3 = 0
    for t in ts:
        tot += 1
        if not test_BE(N, t).startswith("SURV"):
            continue
        k1 += 1
        vF = test_FJ(N, t)
        if vF.startswith("excluded"):
            print("  N=%d %s rank %d: %s" % (N, fmt(t), 1 + sum(t.values()), vF), flush=True)
            continue
        k2 += 1
        vG = test_G(N, t)
        vH = test_H(N, t) if not vG.startswith("excluded") else ""
        if vG.startswith("excluded") or vH.startswith("excluded"):
            print("  N=%d %s rank %d: passes F,J; %s" % (N, fmt(t), 1 + sum(t.values()),
                  vG if vG.startswith("excluded") else vH), flush=True)
            continue
        k3 += 1
        print("  SURVIVOR N=%d %s rank %d | FJ: %s | G: %s | H: %s | N powerful (src Cor. 10.10): %s"
              % (N, fmt(t), 1 + sum(t.values()), vF, vG[:40], vH[:40], powerful(N)), flush=True)
    c1 += k1; c2 += k2; c3 += k3
    print("N=%d types=%d pass_BE=%d pass_FJ=%d pass_GH=%d (%.0f s)" % (N, len(ts), k1, k2, k3, time.time() - T0), flush=True)
print("total: %d types, rank <= %d, %d <= N < %d; pass B,E: %d; pass F,J: %d; pass G,H: %d; %.1f s"
      % (tot, R, lo, hi, c1, c2, c3, time.time() - T0))
