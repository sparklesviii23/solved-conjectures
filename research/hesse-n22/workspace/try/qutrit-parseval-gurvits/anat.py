"""Part 2 (floating point): anatomy of a Parseval frame for a bound: worst Y (mu, eigenvalues, bias ratio), per-triple contributions,
and the support analysis (largest r when Y may live on at most s rays, by enumeration of supports).
argv: frame (hesse | tet | trine | json file with rows having 'x' and 'n' : takes the row with largest r), kind."""
import sys, json
from itertools import combinations
import numpy as np
from pg import *
def load(arg):
    if arg == "hesse": return "Hesse SIC", *hesse()
    if arg == "tet": return "flagged tetrahedron", *flagged_tetrahedron()
    if arg == "trine": return "flagged trine", *trine_flag()
    r = max(json.load(open(arg)), key=lambda r: r["r"]); x = np.array(r["x"]); n = r["n"]; c, R = frame((x[:3*n] + 1j*x[3*n:]).reshape(n, 3)); return "worst of %s (n = %d)" % (arg, n), c, R
def report(name, c, R, kind, rng):
    n = len(c); Ts, wt, D = gurvits(c, R); r, y = (r_exact(c, R, rng)[0::2] if kind == "EX" else r_value(c, R, kind, tol=1e-11))
    print("=== %s | bound %s | n = %d | r = %.7f | rho(3/4) = %+.5f | v_crit = %.6f" % (name, kind, n, r, 12*r - 1, 1 - 3*r))
    print("    c = %s" % np.round(c, 4).tolist()); print("    overlaps |<psi_i|psi_j>|^2:"); G = abs(R.conj() @ R.T)**2
    for row in G: print("      " + " ".join("%.3f" % v for v in row))
    print("    worst Y (normalised sum c_i mu_i = 1):")
    for i in range(n):
        a = y[i, 0]; rad = np.linalg.norm(y[i, 1:]); print("      ray %d: c %.4f | mu %.5f | c*mu %.5f | eig (%.5f, %.5f) | beta %s" % (i, c[i], 2*a, 2*a*c[i], a + rad, a - rad, "%.4f" % (rad/a) if a > 1e-8 else "  -"))
    if kind != "EX":
        con = sorted(((wt[q]*(ub_direct(R, y, Ts[q], kind) - r*sum(2*y[i, 0] for i in Ts[q])), Ts[q], D[q], wt[q]) for q in range(len(Ts)) if wt[q] > 1e-14), reverse=True)
        pos = [x for x in con if x[0] > 1e-12]; print("    per-triple w(T)(UB - r mu_T): %d of %d weighted triples positive, sum of positives %+.5f, sum of negatives %+.5f (total 0 at the optimum)" % (len(pos), len(con), sum(x[0] for x in pos), sum(x[0] for x in con if x[0] <= 1e-12)))
        print("      most positive: " + "; ".join("%s D=%.3f %+.5f" % (T, d, v) for v, T, d, w in con[:4])); print("      most negative: " + "; ".join("%s D=%.3f %+.5f" % (T, d, v) for v, T, d, w in con[-4:]))
        print("    support analysis (Y restricted to s rays, best support by enumeration):")
        for s in range(1, n + 1):
            best = max(((r_value(c, R, kind, support=set(S))[0], S) for S in combinations(range(n), s)), key=lambda t: (-1 if t[0] != t[0] else t[0]))
            print("      s = %d: r = %.7f  rho(3/4) = %+.5f  v_crit = %.5f  support %s" % (s, best[0], 12*best[0] - 1, 1 - 3*best[0], best[1]))
    return r, y
if __name__ == "__main__":
    rng = np.random.default_rng(0); name, c, R = load(sys.argv[1]); report(name, c, R, sys.argv[2], rng)
