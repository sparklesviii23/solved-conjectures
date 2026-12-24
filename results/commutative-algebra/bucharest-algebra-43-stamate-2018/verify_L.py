"""verify_L.py -- exact check of the 3L-generated family
H(L) = < g*b + j*d : b in B, 0 <= j < L >, B = (67,71,111), d = 202, g = 6L-5.
Observed: e = 3L, t = 12L-10 = 4e-10, almost symmetric.  (No proof; each line is an exact computation.)"""
import subprocess
B = [67, 71, 111]; d = 202
lines = []
Ls = list(range(1, 9))
for L in Ls:
    g = 6 * L - 5
    lines.append([g * b + j * d for b in B for j in range(L)])
inp = "\n".join(" ".join(map(str, l)) for l in lines) + "\n"
out = subprocess.run(["./ns", "-q"], input=inp, capture_output=True, text=True).stdout.splitlines()
for L, o in zip(Ls, out):
    p = o.split("|"); m, F, gg, e, t = map(int, p[1].split())
    print(f"L={L} g={6*L-5} m={m} F={F} genus={gg} e={e} t={t} 4e-10={4*e-10} {p[2].strip()}")
