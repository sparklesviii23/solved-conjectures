"""Cross-check ns.c against nsg.py (independent code paths) on random generating sets."""
import random, subprocess, sys
sys.path.insert(0, '.')
from nsg import NS
random.seed(1)
lines = []
for _ in range(3000):
    e = random.randint(3, 7); m = random.randint(5, 40)
    lines.append([m] + [random.randint(m + 1, 3 * m) for _ in range(e - 1)])
inp = "\n".join(" ".join(map(str, l)) for l in lines) + "\n"
out = subprocess.run(["./ns", "v"], input=inp, capture_output=True, text=True).stdout.splitlines()
bad = n = 0
for l, o in zip(lines, out):
    if o.startswith("ERR"):
        continue
    S = NS(l); n += 1
    p = o.split("|"); m, F, g, e, t = map(int, p[1].split())
    ng = "NG=1" in p[2]; asy = "AS=1" in p[2]; pf = list(map(int, p[3].split()[1:]))
    if (S.m, S.F, S.genus, S.e, S.t, S.NG(), S.AS(), S.PF) != (m, F, g, e, t, ng, asy, pf):
        bad += 1
print("compared", n, "mismatches", bad)
