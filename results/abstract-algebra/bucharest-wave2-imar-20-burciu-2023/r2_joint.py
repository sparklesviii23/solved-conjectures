"""Tests F (explicit rational rows) and J (pairs of rational rows), answer_r2.md Section 6.

For each singleton class a (unique simple X_a), rows(N, t, a) lists every admissible integer row
c^a_W = h_W(X_a) as multisets of values on the dimension classes (r2_rows.py).  Test F: every list is
non-empty.  Test J: for every pair of singleton classes a != b there are rows c^a, c^b and a pairing of
the objects inside each class (a bijection between the two multisets) such that
  (J1) d_b c^a_{X_b} = d_a c^b_{X_a}                  (s is symmetric),
  (J2) sum_W d_W^2 c^a_W c^b_W = 0                    (rows X_a and X_b of s are orthogonal),
  (J3) (1/N) sum_W d_W^2 (c^a_W)^2 c^b_W  and  (1/N) sum_W d_W^2 (c^b_W)^2 c^a_W  are non-negative
       integers (Verlinde: N_{X_a X_a}^{X_b} and N_{X_b X_b}^{X_a}).
Pairings inside a class are enumerated exactly when the class has at most PMAX objects; for a larger
class J2/J3 are not used on that pair (reported as INCONCLUSIVE for the pair, never as an exclusion)."""
import os, sys
from itertools import permutations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_lib as L
from r2_rows import rows

PMAX = 7


def pair_sums(x, y):
    """Set of (sum x_i y_i, sum x_i^2 y_i, sum y_i^2 x_i) over all bijections between multisets x, y."""
    out = set()
    for p in set(permutations(y)):
        out.add((sum(u * v for u, v in zip(x, p)), sum(u * u * v for u, v in zip(x, p)),
                 sum(v * v * u for u, v in zip(x, p))))
    return out


def joint_ok(N, t, a, b, ra, rb):
    """Is some pair of rows (from ra, rb) compatible?  Returns True, False or None (inconclusive)."""
    big = [B for B in t if t[B] > PMAX]
    if big:
        return None
    for (_, _, pa) in ra:
        for (_, _, pb) in rb:
            if b * pa[b][0] != a * pb[a][0]:
                continue
            # unit contributes (a b, a^2 b, b^2 a)
            S = {(a * b, a * a * b, b * b * a)}
            for B in sorted(t):
                w = B * B
                ps = pair_sums(pa[B], pb[B])
                S = {(s0 + w * p0, s1 + w * p1, s2 + w * p2) for (s0, s1, s2) in S for (p0, p1, p2) in ps}
            for (s0, s1, s2) in S:
                if s0 == 0 and s1 % N == 0 and s2 % N == 0 and s1 >= 0 and s2 >= 0:
                    return True
    return False


def test_FJ(N, t):
    sing = [a for a in sorted(t) if t[a] == 1]
    R = {}
    for a in sing:
        try:
            comp, R[a] = rows(N, t, a)
        except L.TooBig:
            R[a] = None
            continue
        if not R[a]:
            return "excluded by Test F (class %d)" % a
        if not comp:
            R[a] = None                 # too many rows to pair: J not applied to this class
    inc = []
    for i, a in enumerate(sing):
        for b in sing[i + 1:]:
            if R[a] is None or R[b] is None:
                inc.append((a, b)); continue
            v = joint_ok(N, t, a, b, R[a], R[b])
            if v is False:
                return "excluded by Test J (classes %d, %d)" % (a, b)
            if v is None:
                inc.append((a, b))
    nrows = {a: (len(R[a]) if R[a] is not None else "cap") for a in sing}
    return "SURVIVES (rows %s%s)" % (nrows, ", J inconclusive for %s" % inc if inc else "")


if __name__ == "__main__":
    N = int(sys.argv[1]); t = eval(sys.argv[2])
    print(L.fmt(t), test_FJ(N, t))
