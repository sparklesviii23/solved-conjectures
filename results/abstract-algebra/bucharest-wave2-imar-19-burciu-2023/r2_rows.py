"""Explicit integer rows of a singleton class (answer_r2.md, Section 6).
For type t at FPdim N and the unique simple X of dimension a, find the integer rows c_W = h_W(X), as
multisets of values on each dimension class, with c_1 = a, |c_W| < a, (a/gcd(a,d_W)) | c_W, S1 = 0,
S2 = N, n = S3/N a non-negative integer, E = S4/N an integer, and (n, E) realised by a decomposition
of X (x) X (r2_lib.decomposable).
rows(N, t, a) returns (complete, list of (n, E, {b: values})): complete is False if more than RMAX rows
exist (only the first RMAX are returned).  Raises r2_lib.TooBig when a state cap is reached.
Meet in the middle over the dimension classes, joined on (S1, S2)."""
import os, sys
from math import comb
from collections import defaultdict
from itertools import combinations_with_replacement as cwr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_lib as L

STATECAP = 1_500_000     # total stored sum tuples over all layers
MSCAP = 1_000_000        # multisets per class
RMAX = 3000


def rows(N, t, a):
    assert t[a] == 1
    cls = sorted(t, reverse=True)
    contrib = {}
    for b in cls:
        vals = [c for c in L._vals(a, 1, b) if b * b * c * c <= N - a * a]
        if comb(len(vals) + t[b] - 1, t[b]) > MSCAP:
            raise L.TooBig
        w = b * b
        d = defaultdict(list)
        for ms in cwr(vals, t[b]):
            k = (sum(w * c for c in ms), sum(w * c * c for c in ms),
                 sum(w * c ** 3 for c in ms), sum(w * c ** 4 for c in ms))
            if k[1] <= N:
                d[k].append(ms)
        contrib[b] = d
    # meet in the middle over classes: split so that the products of key counts are balanced
    import math
    logs = [math.log(max(1, len(contrib[b]))) for b in cls]
    acc, k = 0.0, 0
    while k < len(cls) - 1 and acc + logs[k] <= sum(logs) / 2:
        acc += logs[k]; k += 1
    k = max(k, 1)

    def half(group, unit):
        out = defaultdict(list)          # (S1, S2) -> list of (S3, S4, keys)
        count = 0

        def rec(i, s, keys):
            nonlocal count
            if i == len(group):
                out[(s[0], s[1])].append((s[2], s[3], keys))
                count += 1
                if count > STATECAP:
                    raise L.TooBig
                return
            for kk in contrib[group[i]]:
                if s[1] + kk[1] <= N:
                    rec(i + 1, (s[0] + kk[0], s[1] + kk[1], s[2] + kk[2], s[3] + kk[3]), keys + (kk,))
        rec(0, unit, ())
        return out

    GA, GB = cls[:k], cls[k:]
    A = half(GA, (a, a * a, a ** 3, a ** 4))
    B = half(GB, (0, 0, 0, 0))
    res, complete, dec = [], True, {}
    for (s1, s2), xs in A.items():
        ys = B.get((-s1, N - s2))
        if not ys:
            continue
        for (x3, x4, kx) in xs:
            for (y3, y4, ky) in ys:
                s3, s4 = x3 + y3, x4 + y4
                if s3 % N or s4 % N or s3 < 0:
                    continue
                nE = (s3 // N, s4 // N)
                if nE not in dec:
                    dec[nE] = L.decomposable(a, t, *nE)
                if not dec[nE]:
                    continue
                # expand the multisets behind each key
                parts = [(b, contrib[b][kk]) for b, kk in zip(GA + GB, kx + ky)]
                def expand(i, acc):
                    nonlocal complete
                    if len(res) >= RMAX:
                        complete = False
                        return
                    if i == len(parts):
                        res.append((nE[0], nE[1], dict(acc)))
                        return
                    b, mss = parts[i]
                    for ms in mss:
                        acc[b] = ms
                        expand(i + 1, acc)
                    del acc[b]
                expand(0, {})
                if not complete:
                    return complete, res
    return complete, res


if __name__ == "__main__":
    N = int(sys.argv[1])
    t = eval(sys.argv[2])
    for a in map(int, sys.argv[3:]):
        comp, R = rows(N, t, a)
        print("N=%d %s class %d: %d rows%s" % (N, L.fmt(t), a, len(R), "" if comp else " (truncated)"))
        for n, E, q in R[:20]:
            print("  n=%d E=%d " % (n, E) + " ".join("%d:%s" % (b, list(q[b])) for b in sorted(q)))
