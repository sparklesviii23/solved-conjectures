"""Best near-misses per dyadic block of n (Tblk lines of mk.txt from pdelta.c).
t*(k,i) = max over 2^i <= n < 2^(i+1) of  (1-1/k) ln p(n) - ln Delta_k(n).
Random model: Delta_k(n) ~ uniform on [0, g/2], g ~ k p(n)^(1-1/k), so t = -ln U - ln(k/2), and the maximum
over a block of 2^i values is about i ln 2 - ln(k/2) + Gumbel (mean 0.577, sd 1.28).
Conjecture A_k (equivalent to the asymptotic formula) says t*(k,i) / ln p(2^i) -> 0.
usage: python -I analyze_tblk.py MKFILE LOGPFILE OUT
"""
import sys, math
import numpy as np
logp = np.loadtxt(sys.argv[2])
out = open(sys.argv[3], "w")
out.write("# k: residual R = t* - i ln2 + ln(k/2) over blocks i = 8..19 (model: mean 0.58, sd 1.28); "
          "largest t*/ln p(n*) over blocks i >= 8; block 19 (n in [524288, 10^6]) values\n")
for line in open(sys.argv[1]):
    if not line.startswith("Tblk"):
        continue
    head, vals = line.split(":", 1)
    k = int(head.split()[1][2:])
    R, ratio, last = [], [], None
    for tok in vals.split():
        i, n, t = tok.split(",")
        i, n, t = int(i), int(n), float(t)
        if i >= 8:
            R.append(t - i * math.log(2) + math.log(k / 2))
            ratio.append(t / logp[n])
            last = (n, t, t / logp[n])
    R = np.array(R)
    out.write(f"k={k:3d}  mean R={R.mean():+.2f}  sd R={R.std():.2f}  max R={R.max():+.2f}  "
              f"max t*/ln p={max(ratio):.4f}  block19: n*={last[0]} t*={last[1]:.2f} t*/ln p={last[2]:.5f}\n")
out.close()
print(open(sys.argv[3]).read())
