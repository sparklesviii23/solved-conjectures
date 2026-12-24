"""Exclusion certificate for the type T* = [1, 6, 10, 12^2, 15^3, 20^4, 30^9], N = 10800
(answer_r2.md, Theorem 5).

X6 is the only simple of dimension 6, so it is Galois-fixed and c_W := h_W(X6) = s_{W,X6}/d_W
is a rational integer for every simple W.  Constraints:
  c_1 = 6;  for W != 1:  |c_W| < 6 (Lemma K),  (6/gcd(6,d_W)) | c_W  (since d_W c_W = 6 h_{X6}(W));
  sum_W d_W^2 c_W   = 0      (row X6 orthogonal to row 1),
  sum_W d_W^2 c_W^2 = N      (norm of row X6).
Verlinde: N_{X6,X6}^{X6} = (1/N) sum_W d_W^2 c_W^3 must be an integer.
The script counts all labelled solutions of the two linear/quadratic constraints, then the residues of
S3 = sum d_W^2 c_W^3 modulo 27, 16, 25.  Exact integer arithmetic throughout."""
from math import gcd
from collections import Counter
N = 10800
objs = [6] + [10] + [12] * 2 + [15] * 3 + [20] * 4 + [30] * 9      # non-unit simples
def vals(d):
    step = 6 // gcd(6, d)
    return [c for c in range(-5, 6) if c % step == 0]
# DP over the 20 non-unit objects; state (S1, S2, S3 mod 10800) -> number of labelled rows
st = Counter({(1 * 6, 36, 216 % N): 1})
for d in objs:
    new = Counter()
    w = d * d
    for (s1, s2, s3), k in st.items():
        for c in vals(d):
            t2 = s2 + w * c * c
            if t2 > N:
                continue
            new[(s1 + w * c, t2, (s3 + w * c ** 3) % N)] += k
    st = new
fin = Counter()
for (s1, s2, s3), k in st.items():
    if s1 == 0 and s2 == N:
        fin[s3] += k
tot = sum(fin.values())
print("labelled integer rows of X6 (norm + orthogonality + bounds + divisibility):", tot)
for p in (27, 16, 25):
    r = Counter()
    for s3, k in fin.items():
        r[s3 % p] += k
    print("S3 mod %d:" % p, dict(sorted(r.items())))
print("rows with N_{66}^6 integral (S3 = 0 mod 10800):", fin.get(0, 0))
