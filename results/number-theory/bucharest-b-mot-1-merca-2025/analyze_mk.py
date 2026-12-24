"""Compare exact M_k(10^j) (computed for n <= N by pdelta.c) with the random-integer model.

Model: for n >= 0, the event {Delta_k(n) <= d} is independent with probability
    P_n = min(1, (2d+1) / (k * p(n)^(1-1/k))).
Then  P(M_k(d) < N0) = prod_{n >= N0} (1 - P_n) ~ exp(-T(N0)),  T(N0) = sum_{n >= N0} P_n,
so W := T(M_k(d)+1) is approximately Exp(1), and the median of M_k(d) is the least N0 with
T(N0+1) <= log 2.

Asymptotics (alpha = 1 - 1/k, c = pi*sqrt(2/3)):
    sqrt(M_k(d)) = [log d + ((3k-2)/k) log log d + C_k + G] / (alpha c) + o(1),
    C_k = 2 log 2 - log((k-1)c) + alpha log(4 sqrt 3) - ((3k-2)/k) log(alpha c),
G standard Gumbel (mean 0.5772, median 0.3665, sd 1.2825) in the model.
Leading term: M_k(d) ~ 3k^2/(2 pi^2 (k-1)^2) * (log d)^2.

usage: python -I analyze_mk.py DATADIR OUTFILE
"""
import sys, math
import numpy as np

datadir, outfile = sys.argv[1], sys.argv[2]
logp = np.loadtxt(f"{datadir}/logp.txt")
N = len(logp) - 1
c = math.pi * math.sqrt(2.0 / 3.0)
GAMMA = 0.5772156649

Mpow, Cpow, Msmall = {}, {}, {}
for line in open(f"{datadir}/mk.txt"):
    if line.startswith(("Mpow", "Cpow", "Msmall")):
        head, vals = line.split(":", 1)
        tag, kk = head.split()
        k = int(kk[2:])
        arr = [int(v) for v in vals.split()]
        {"Mpow": Mpow, "Cpow": Cpow, "Msmall": Msmall}[tag][k] = arr

out = open(outfile, "w")
def w(s=""):
    out.write(s + "\n")

w(f"# model test, data n <= N = {N}")
w("# columns: k j M=M_k(10^j) Nmed(model median) M/Nmed M/A1 W=T(M+1) G  count C_k(10^j) vs model E")
summary = []
for k in sorted(Mpow):
    a = 1.0 - 1.0 / k
    # log S[n] = log sum_{m >= n} p(m)^(-a), with an analytic tail beyond N
    x = -a * logp
    tail = x[-1] + math.log(2 * math.sqrt(N) / (a * c))  # sum_{m>N} ~ p(N)^-a * 2 sqrt(N)/(a c)
    rev = np.logaddexp.accumulate(np.concatenate(([tail], x[::-1])))
    logS = rev[::-1]          # logS[n] for n = 0..N, logS[N+1] = tail
    Ck = 2 * math.log(2) - math.log((k - 1) * c) + a * math.log(4 * math.sqrt(3)) - ((3 * k - 2) / k) * math.log(a * c)
    Ws, Gs, rows = [], [], []
    for j, M in enumerate(Mpow[k]):
        d = 10 ** j
        L2 = math.log(2 * d + 1) - math.log(k)  # log((2d+1)/k)
        logT_top = L2 + logS[N + 1]
        if logT_top > math.log(1e-6) or M >= N:
            continue  # a hit beyond the computed range is not negligible: skip
        if j < 3:
            continue
        # median: least N0 with T(N0+1) <= log 2 (only valid where P_n < 1 there)
        thr = math.log(math.log(2)) - L2
        idx = np.searchsorted(-logS, -thr)  # first index with logS <= thr
        Nmed = max(int(idx) - 1, 0)
        logW = L2 + logS[M + 1]
        W = math.exp(logW)
        lg = math.log(d)
        G = a * c * math.sqrt(M) - lg - ((3 * k - 2) / k) * math.log(lg) - Ck
        A1 = (lg / (a * c)) ** 2
        # expected count sum_n min(1, P_n)
        n1 = int(np.searchsorted(a * logp, L2, side="right"))  # p(n)^a <= (2d+1)/k for n < n1
        E = n1 + math.exp(L2 + logS[n1]) if n1 <= N else float(N + 1)
        Cnt = Cpow[k][j]
        Ws.append(W); Gs.append(G)
        rows.append((j, M, Nmed, M / Nmed if Nmed else float("nan"), M / A1, W, G, Cnt, E))
    for r in rows:
        if r[0] % 10 == 0 or r[0] == rows[-1][0]:
            w(f"{k:3d} {r[0]:4d} {r[1]:7d} {r[2]:7d} {r[3]:.3f} {r[4]:.3f} {r[5]:.3f} {r[6]:+.2f}   {r[7]:6d} {r[8]:9.1f}")
    Ws, Gs = np.array(Ws), np.array(Gs)
    jlast = rows[-1][0]
    # least-squares slope of sqrt(M) against log d + ((3k-2)/k) log log d over the tested j
    X = np.array([math.log(10 ** r[0]) + ((3 * k - 2) / k) * math.log(math.log(10 ** r[0])) for r in rows])
    Y = np.array([math.sqrt(r[1]) for r in rows])
    slope = float(np.polyfit(X, Y, 1)[0])
    summary.append((k, len(rows), jlast, float(Ws.mean()), float((Ws > 1).mean()), float((Ws < math.log(2)).mean()),
                    float(Gs.mean()), float(Gs.std()), slope, 1 / (a * c), rows[-1][4]))
w()
w("# summary per k over tested j (3 <= j <= jmax, tail beyond N below 1e-6)")
w("# k  #j  jmax  mean(W)[1]  P(W>1)[0.368]  P(W<log2)[0.5]  mean(G)[0.577]  sd(G)[1.283]  slope[1/(alpha c)]  M/A1 at jmax")
for s in summary:
    w(f"{s[0]:3d} {s[1]:4d} {s[2]:5d}  {s[3]:.3f}  {s[4]:.3f}  {s[5]:.3f}  {s[6]:+.3f}  {s[7]:.3f}  {s[8]:.4f} [{s[9]:.4f}]  {s[10]:.3f}")
out.close()
print(open(outfile).read()[-3000:])
