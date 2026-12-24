"""Compact table of M_k(10^j) (exact data, n <= 10^6) next to the leading prediction
A1 = 3k^2/(2 pi^2 (k-1)^2) (log d)^2 and the model median, from data/mk_model_test.txt.
usage: python -I make_table.py data/mk_model_test.txt OUT
"""
import sys, math
rows = {}
for line in open(sys.argv[1]):
    if line.startswith("#") or not line.strip():
        continue
    f = line.split()
    if len(f) < 10 or not f[3].isdigit():
        continue
    k, j, M, Nmed = int(f[0]), int(f[1]), int(f[2]), int(f[3])
    rows[(k, j)] = (M, Nmed)
ks = [2, 3, 4, 5, 10, 100]
out = open(sys.argv[2], "w")
out.write("# M_k(10^j) exact (n <= 10^6) / model median / leading term 3k^2(log d)^2/(2 pi^2 (k-1)^2); '-' = outside the reliable range\n")
out.write("   j | " + " | ".join(f"k={k:<3d} M / median / lead" for k in ks) + "\n")
for j in [70, 100, 150, 200, 300, 400, 500, 600, 800, 1000]:
    cells = []
    for k in ks:
        if (k, j) in rows:
            M, Nm = rows[(k, j)]
            A1 = 3 * k * k / (2 * math.pi ** 2 * (k - 1) ** 2) * (j * math.log(10)) ** 2
            cells.append(f"{M:7d} / {Nm:7d} / {A1:7.0f}")
        else:
            cells.append(f"{'-':>7} / {'-':>7} / {'-':>7}")
    out.write(f"{j:4d} | " + " | ".join(cells) + "\n")
out.close()
print(open(sys.argv[2]).read())
