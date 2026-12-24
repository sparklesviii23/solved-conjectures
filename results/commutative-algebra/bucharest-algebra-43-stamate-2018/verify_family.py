"""verify_family.py -- exact checks of the two families in answer.md.
(1) H_k = < m, m+1, m+3, ..., m+2k-1, m+2k >, m = 4k+2  (k >= 2, e = k+2):
    claim F = 12k+5, PF = {m+2j, F-m-2j : 1<=j<=k-1} u {F}, t = 2k-1 = 2e-5, AS, NG.
(2) e = 6 family W(alpha,gamma) = < 7B, 7B + d >, B = (alpha*gamma-alpha+1, alpha*gamma-gamma+1,
    alpha^2-alpha+1), d = -5 b1 + (alpha-5) b2 + (gamma-6) b3 : record e, t, AS, NG (no proof)."""
import subprocess, sys
from math import gcd

def run(lines):
    inp = "\n".join(" ".join(map(str, l)) for l in lines) + "\n"
    return subprocess.run(["./ns", "v"], input=inp, capture_output=True, text=True).stdout.splitlines()

K = range(2, 61)
fam = []
for k in K:
    m = 4 * k + 2
    fam.append([m, m + 1] + [m + 2 * i + 1 for i in range(1, k)] + [m + 2 * k])
ok = 0
for k, o in zip(K, run(fam)):
    p = o.split("|"); mm, F, g, e, t = map(int, p[1].split()); pf = list(map(int, p[3].split()[1:]))
    m = 4 * k + 2; Fc = 12 * k + 5
    pfc = sorted([m + 2 * j for j in range(1, k)] + [Fc - m - 2 * j for j in range(1, k)] + [Fc])
    good = (F == Fc and pf == pfc and t == 2 * k - 1 and e == k + 2 and g == 7 * k + 2
            and "NG=1" in p[2] and "AS=1" in p[2])
    ok += good
    if not good:
        print("FAIL k=", k, o)
print(f"family (1): {ok}/{len(K)} members k=2..60 match all claims")

rows = []; keys = []
for al in range(9, 31):
    for ga in range(7, 31):
        B = [al * ga - al + 1, al * ga - ga + 1, al * al - al + 1]
        d = -5 * B[0] + (al - 5) * B[1] + (ga - 6) * B[2]
        if d <= 0 or gcd(7, d) != 1 or gcd(gcd(B[0], B[1]), B[2]) != 1:
            continue
        A = [7 * b for b in B]
        rows.append(A + [a + d for a in A]); keys.append((al, ga, d))
res = run(rows)
cnt = {"t14AS": 0, "other": 0}
others = []
for kk, o in zip(keys, res):
    p = o.split("|"); mm, F, g, e, t = map(int, p[1].split())
    if e == 6 and t == 14 and "AS=1" in p[2] and "NG=1" in p[2]:
        cnt["t14AS"] += 1
    else:
        cnt["other"] += 1; others.append((kk, o[:80]))
print("family (2): tested", len(keys), "AS with e=6,t=14:", cnt["t14AS"], "other:", cnt["other"])
for x in others[:15]:
    print("  other", x)
