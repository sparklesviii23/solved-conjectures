# Targeted class: D = all sets of size <= s-1, plus every T of size >= s all of whose s-subsets avoid N,
# where N = complements of a family Phi of (n-s)-sets.  If |shadow(Phi)| < |Phi| then the s-sets in N cannot be
# matched into (s+1)-supersets in U, so sdepth(I_D) <= s; then sdepth(S/I_D) >= s would contradict Conj 6.2(3).
import itertools, sys
def colex(n, r, m):
    L = sorted(itertools.combinations(range(n), r), key=lambda S: sorted(S, reverse=True))
    return L[:m]
def build(n, s, Phi):
    full = (1 << n) - 1
    N = set(full & ~sum(1 << v for v in S) for S in Phi)
    D = []
    for T in range(1 << n):
        k = bin(T).count('1')
        if k <= s - 1: D.append(T); continue
        ok = all(((T >> 0) or True) for _ in [0])
        # all s-subsets of T avoid N
        el = [v for v in range(n) if T >> v & 1]
        if all(sum(1 << v for v in S) not in N for S in itertools.combinations(el, s)): D.append(T)
    Dset = set(D)
    fac = [T for T in D if not any((T | 1 << v) in Dset for v in range(n) if not T >> v & 1)]
    return "%d %s" % (n, " ".join("%x" % f for f in fac))
for n in range(7, 11):
    for s in range((n + 2) // 2, n - 1):
        r = n - s
        tot = len(list(itertools.combinations(range(n), r)))
        for m in range(1, tot + 1):
            Phi = colex(n, r, m)
            sh = set(T for S in Phi for T in itertools.combinations(S, r - 1))
            if len(sh) < len(Phi):
                print(build(n, s, Phi), "# n=%d s=%d |Phi|=%d |shadow|=%d" % (n, s, m, len(sh)))
