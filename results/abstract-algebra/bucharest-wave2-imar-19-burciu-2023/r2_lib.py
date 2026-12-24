"""Shared routines for the round-2 sweep (answer_r2.md, Section 4).

types_capped(N, R): all types [1, d^(n_d)] of a simple perfect integral modular category of FPdim N
  and rank <= R allowed by Lemma A: d > 1, d^2 | N, d^2 < N, d not a prime power, 1 + sum n_d d^2 = N.
test_BE(N, t): Tests B and E of round 1 (check_types.check, imported unchanged).
test_F(N, t): rational-row test.  For each class a with exactly one simple X (X is Galois-fixed and
  self-dual), the values c_W = h_W(X) are integers with
     c_1 = a;  |c_W| < a and (a/gcd(a,d_W)) | c_W for W != 1;
     sum d_W^2 c_W = 0;  sum d_W^2 c_W^2 = N;
  and (n, E) := ((1/N) sum d_W^2 c_W^3, (1/N) sum d_W^2 c_W^4) = (N_{XX}^X, dim End(X (x) X))
  must be non-negative integers realised by a decomposition X (x) X = 1 + sum_{Z != 1} n_Z Z with sum n_Z d_Z = a^2 - 1,
  n_X = n and 1 + sum n_Z^2 = E.  The test fails if no row satisfies all of this.
All arithmetic is exact (Python integers)."""
import os, sys
from math import gcd, isqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_types import check as check_BE


def is_pp(n):
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            return n == 1
        p += 1
    return True


def dims(N):
    return [d for d in range(2, isqrt(N) + 1) if N % (d * d) == 0 and d * d < N and not is_pp(d)]


def types_capped(N, R):
    ds = sorted(dims(N), reverse=True)
    out = []

    def rec(i, rem, cur, cnt):
        if rem == 0:
            out.append({d: k for d, k in cur if k})
            return
        if i == len(ds):
            return
        d2 = ds[i] ** 2
        for k in range(min(rem // d2, R - 1 - cnt), -1, -1):
            rec(i + 1, rem - k * d2, cur + [(ds[i], k)], cnt + k)

    rec(0, N - 1, [], 0)
    return out


def test_BE(N, t):
    return check_BE(N, dict(t))


def decomposable(a, t, n, E):
    """Is there X (x) X = 1 + sum_{Z != 1} n_Z Z with sum n_Z d_Z = a^2 - 1, n_X = n, 1 + sum n_Z^2 = E?
    X is the unique simple of dimension a.  Fix n_X = n; DP over the other non-unit simples with
    dict (dimension used) -> bitmask of reachable sums of squares (bit e set iff sum n_Z^2 = e)."""
    target = a * a - 1 - n * a
    e0 = E - 1 - n * n
    if target < 0 or e0 < 0:
        return False
    full = (1 << (e0 + 1)) - 1
    objs = []
    for b in sorted(t, reverse=True):
        objs += [b] * (t[b] - (1 if b == a else 0))
    st = {0: 1}
    for b in objs:
        new = {}
        for u, m in st.items():
            k = 0
            while u + k * b <= target and k * k <= e0:
                v = u + k * b
                new[v] = new.get(v, 0) | ((m << (k * k)) & full)
                k += 1
        st = {u: m for u, m in new.items() if m}
    return bool((st.get(target, 0) >> e0) & 1)


class TooBig(Exception):
    pass


CAP = 400_000          # state cap per half; above it Test F is reported as inconclusive, never as an exclusion


def _vals(a, n, b):
    """Allowed values of c^B_W for W != 1 of dimension b: |c| < n a and (a/gcd(a,b)) | c."""
    step = a // gcd(a, b)
    return [c for c in range(-(n * a - 1), n * a) if c % step == 0]


def _half(N2, a, n, objs, unit):
    """DP over a list of objects (their dimensions): dict (S1, S2) -> set of (S3, S4), exact,
    with S2 <= N2 (a sum of non-negative terms, so the cut loses nothing)."""
    st = {unit}
    for b in objs:
        vals = _vals(a, n, b)
        w = b * b
        new = set()
        for (s1, s2, s3, s4) in st:
            for c in vals:
                t2 = s2 + w * c * c
                if t2 > N2:
                    continue
                new.add((s1 + w * c, t2, s3 + w * c ** 3, s4 + w * c ** 4))
        st = new
        if len(st) > CAP:
            raise TooBig
    out = {}
    for (s1, s2, s3, s4) in st:
        out.setdefault((s1, s2), set()).add((s3, s4))
    return out


def class_candidates(N, a, t):
    """Class-sum rows.  B = the class of dimension a, n = |B|, c_W = sum_{X in B} h_W(X) (an integer,
    since B is a union of Galois orbits).  Returns all (S3/N, S4/N) with S3, S4 divisible by N and
    S3 >= 0, over integer rows with c_1 = n a, S1 = sum d_W^2 c_W = 0 and S2 = sum d_W^2 c_W^2 = n N.
    For n = 1 this is the row of the unique simple X of dimension a.  Meet in the middle on (S1, S2)."""
    import math
    n = t[a]
    objs = []
    for b in sorted(t, reverse=True):
        objs += [b] * t[b]
    sizes = [len(_vals(a, n, b)) for b in objs]
    tot = sum(math.log(x) for x in sizes)
    acc, k = 0.0, 0
    while k < len(objs) and acc + math.log(sizes[k]) <= tot / 2:
        acc += math.log(sizes[k]); k += 1
    u = n * a
    A = _half(n * N, a, n, objs[:k], (u, u * u, u ** 3, u ** 4))
    B = _half(n * N, a, n, objs[k:], (0, 0, 0, 0))
    out = set()
    for (s1, s2), xs in A.items():
        ys = B.get((-s1, n * N - s2))
        if not ys:
            continue
        for (x3, x4) in xs:
            for (y3, y4) in ys:
                s3, s4 = x3 + y3, x4 + y4
                if s3 % N == 0 and s4 % N == 0 and s3 >= 0:
                    out.add((s3 // N, s4 // N))
    return out


def row_candidates(N, a, t):
    assert t[a] == 1
    return class_candidates(N, a, t)


def test_G(N, t, classes=None):
    """Class-sum test for every class with more than one object: some integer class row must give
    integral (1/N) sum d^2 c^3 >= 0 and (1/N) sum d^2 c^4."""
    inconclusive = []
    for a in sorted(t):
        if t[a] == 1 or (classes is not None and a not in classes):
            continue
        try:
            if not class_candidates(N, a, t):
                return "excluded by Test G (class %d)" % a
        except TooBig:
            inconclusive.append(a)
    if inconclusive:
        return "INCONCLUSIVE (state cap, classes %s)" % inconclusive
    return "SURVIVES"


def row_ok(N, a, t):
    return any(decomposable(a, t, n, E) for (n, E) in sorted(row_candidates(N, a, t)))


def test_F(N, t):
    """'excluded ...', 'SURVIVES' or 'INCONCLUSIVE ...' (state cap reached; never counted as exclusion)."""
    inconclusive = []
    for a in sorted(t):
        if t[a] != 1:
            continue
        try:
            if not row_ok(N, a, t):
                return "excluded by Test F (class %d)" % a
        except TooBig:
            inconclusive.append(a)
    if inconclusive:
        return "INCONCLUSIVE (state cap, classes %s)" % inconclusive
    return "SURVIVES"


def fmt(t):
    return "[1, " + ", ".join("%d^%d" % (d, t[d]) for d in sorted(t)) + "]"


def prime_powers(N):
    out, n, p = [], N, 2
    while p * p <= n:
        if n % p == 0:
            q = 1
            while n % p == 0:
                n //= p
                q *= p
            out.append(q)
        p += 1
    if n > 1:
        out.append(n)
    return out


KEYCAP = 1_000_000       # cap on (S1, S2) keys in residue_ok; above it the projection is inconclusive


def residue_ok(N, a, t, q, j):
    """Necessary condition (Test H): some integer class row (as in class_candidates: c_1 = n a,
    |c_W| < n a, (a/gcd(a,d_W)) | c_W, S1 = 0, S2 = n N) has S_j = sum d_W^2 c_W^j = 0 mod q, j in {3, 4},
    for a prime power q dividing N.  One-pass DP: dict (S1, S2) -> bitmask of reachable S_j mod q."""
    n = t[a]
    u = n * a
    full = (1 << q) - 1

    def rot(mask, k):
        k %= q
        return ((mask << k) | (mask >> (q - k))) & full if k else mask

    st = {(u, u * u): 1 << (u ** j % q)}
    for b in sorted(t, reverse=True):
        vals = _vals(a, n, b)
        w = b * b
        for _ in range(t[b]):
            new = {}
            for (s1, s2), m in st.items():
                for c in vals:
                    t2 = s2 + w * c * c
                    if t2 > n * N:
                        continue
                    key = (s1 + w * c, t2)
                    new[key] = new.get(key, 0) | rot(m, w * c ** j)
            st = new
            if len(st) > KEYCAP:
                raise TooBig
    m = st.get((0, n * N), 0)
    return bool(m & 1)


def test_H(N, t):
    """Apply residue_ok to every class, every prime power q || N, j = 3 and 4."""
    inconclusive = []
    for a in sorted(t):
        for q in prime_powers(N):
            for j in (3, 4):
                try:
                    if not residue_ok(N, a, t, q, j):
                        return "excluded by Test H (class %d, q=%d, j=%d)" % (a, q, j)
                except TooBig:
                    inconclusive.append((a, q, j))
    if inconclusive:
        return "INCONCLUSIVE (key cap at %s)" % inconclusive
    return "SURVIVES"
