"""Minimal threshold N_d of Conjecture 4, computed for n <= N from the sets
    U_k = { d >= 0 : exists n <= N with p(n) > d+1 and Delta_k(n) <= d }   (union.txt from pdelta.c).
By Theorem 2 of answer.md, for every k >= 2:  M_k(d; N) = L(d)  iff  d not in U_k
(M_k(d; N) = max{n <= N : Delta_k(n) <= d}).  Hence the least K with M_k(d; N) = L(d) for all k >= K is
    N_d(N) = 1 + max{k >= 2 : d in U_k}   (= 2 if d lies in no U_k).
Components of U_k are only printed when their left end is below 10^UCAP, so results are used for d < 10^DCAP.

usage: python -I analyze_nd.py UNIONFILE LOGPFILE OUTFILE DCAP
"""
import sys, math, heapq
import numpy as np

ufile, lpfile, outfile, DCAP = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
BIG = 10 ** (DCAP + 30)

def num(s):
    if s == "TOP":
        return BIG
    if s.startswith("~1e"):
        return BIG if float(s[3:]) > DCAP + 5 else int(10 ** float(s[3:]))
    return int(s)

comps = {}
for line in open(ufile):
    head, rest = line.split(":", 1)
    k = int(head.split()[1])
    L = []
    for tok in rest.split():
        if tok.startswith("["):
            lo, hi = tok[1:-1].split(",")
            L.append((num(lo), num(hi)))
    comps[k] = L
Kmax = max(comps)

# sweep: events at lo (add k) and hi+1 (remove k)
ev = []
for k, L in comps.items():
    for lo, hi in L:
        if lo < 10 ** DCAP:
            ev.append((lo, 1, k))
            ev.append((hi + 1, -1, k))
ev.sort()
active = {}
heap = []
steps = []  # (d_start, Nd)
i = 0
cur = None
while i < len(ev):
    pos = ev[i][0]
    while i < len(ev) and ev[i][0] == pos:
        _, t, k = ev[i]
        active[k] = active.get(k, 0) + t
        if t > 0:
            heapq.heappush(heap, -k)
        i += 1
    while heap and active.get(-heap[0], 0) <= 0:
        heapq.heappop(heap)
    Nd = (1 - heap[0]) if heap else 2
    if pos >= 10 ** DCAP:
        break
    if Nd != cur:
        steps.append((pos, Nd))
        cur = Nd
if steps[0][0] != 0:
    steps.insert(0, (0, 2))

out = open(outfile, "w")
def w(s=""):
    out.write(s + "\n")
w(f"# N_d(N) for 0 <= d < 10^{DCAP}; union data for k = 2..{Kmax}")
mono = all(steps[t][1] < steps[t + 1][1] for t in range(len(steps) - 1))
w(f"# number of constant pieces: {len(steps)}; strictly increasing in d: {mono}")
w("# first pieces (exact):  [d_from, d_to] : N_d")
for t, (s, Nd) in enumerate(steps):
    e = steps[t + 1][0] - 1 if t + 1 < len(steps) else None
    if s < 10 ** 7:
        w(f"  [{s}, {e}] : {Nd}")

# model: E_k(d) = sum_{m>=2} (2d+1) / gap(m^k),  gap(y) = p(n+1)-p(n) with p(n) <= y < p(n+1)
logp = np.loadtxt(lpfile)
def Ek(k, d):
    tot = 0.0
    m = 2
    while True:
        ly = k * math.log(m)
        if ly > logp[-2]:
            break
        n = int(np.searchsorted(logp, ly, side="right")) - 1
        lgap = logp[n + 1] + math.log1p(-math.exp(logp[n] - logp[n + 1]))
        term = math.exp(math.log(2 * d + 1) - lgap)
        tot += term
        if m > 2 and term < 1e-6 * tot:
            break
        m += 1
    return tot
def model_median(d):
    # least K with sum_{k>=K} E_k(d) <= log 2   (P(N_d <= K) = exp(-sum_{k>=K} E_k))
    Es = {}
    k = Kmax
    R = 0.0
    while k >= 2:
        R += Ek(k, d) if math.log(2 * d + 1) < logp[-2] else 0.0
        if R > math.log(2):
            return k + 1, None
        k -= 1
    return 2, None

w()
w("# d = 10^j : observed N_d,  model median,  log2 d + log2 log2 d + 0.28,  observed/log2 d")
def Nd_at(d):
    lo, hi = 0, len(steps) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if steps[mid][0] <= d:
            lo = mid
        else:
            hi = mid - 1
    return steps[lo][1]
for j in range(0, DCAP):
    d = 10 ** j
    obs = Nd_at(d)
    med, _ = model_median(d)
    l2 = math.log2(d) if d > 1 else 0.0
    asym = l2 + math.log2(l2) + 0.28 if l2 > 1 else float("nan")
    w(f"  j={j:3d}  N_d={obs:4d}  median={med:4d}  asym={asym:7.2f}  ratio={obs / l2 if l2 else float('nan'):.3f}")
out.close()
print(open(outfile).read()[:3500])
