"""Compare Tables 1-3 of Merca-Ono-Tsai (arXiv:2501.03754, transcribed below) with our exact data.
usage: python -I check_tables.py MKFILE
"""
import sys

def partitions(N):
    p = [1] + [0] * N
    for n in range(1, N + 1):
        s, j = 0, 1
        while True:
            g1 = j * (3 * j - 1) // 2
            if g1 > n:
                break
            g2 = j * (3 * j + 1) // 2
            sg = 1 if j % 2 else -1
            s += sg * p[n - g1]
            if g2 <= n:
                s += sg * p[n - g2]
            j += 1
        p[n] = s
    return p

def iroot(x, k):
    r = int(round(x ** (1.0 / k)))
    while r ** k > x:
        r -= 1
    while (r + 1) ** k <= x:
        r += 1
    return r

def delta(x, k):
    r = iroot(x, k)
    return min(x - r ** k, (r + 1) ** k - x)

p = partitions(60)
T1 = {10: (6, 15, 26), 20: (2, 102, 2), 30: (21, 228, 957), 40: (89, 1401, 1078), 50: (78, 1153, 9745)}
ok1 = all(tuple(delta(p[n], k) for k in (2, 3, 4)) == v for n, v in T1.items())
print("Table 1 (Delta_2,3,4 at n=10..50):", "all match" if ok1 else "MISMATCH")

ks = [2, 3, 4, 5, 6, 7, 8, 50, 100]
T2 = {0: [35, 5, 7, 2, 2, 2, 2, 2, 2],
      5: [201, 133, 87, 82, 64, 71, 64, 45, 45],
      10: [527, 295, 265, 247, 227, 258, 196, 135, 135],
      15: [1100, 705, 482, 454, 445, 388, 387, 279, 269],
      20: [2058, 1019, 806, 745, 654, 653, 633, 444, 444],
      25: [2595, 1525, 1203, 1052, 971, 978, 890, 663, 662],
      30: [3804, 2135, 1636, 1564, 1337, 1244, 1280, 941, 941],
      35: [5030, 2815, 2444, 1930, 1886, 1747, 1620, 1239, 1221],
      40: [6340, 3714, 2849, 2513, 2366, 2246, 2047, 1565, 1562],
      45: [8253, 4424, 3516, 3178, 2866, 2754, 2685, 2170, 2170],
      50: [9646, 5479, 4314, 3726, 3537, 3411, 3134, 2556, 2368],
      55: [11524, 6808, 5229, 4802, 4169, 3933, 3815, 2909, 2833],
      60: [13723, 8088, 6117, 5318, 4854, 4629, 4506, 3501, 3382],
      65: [15516, 8924, 6961, 6403, 5676, 5502, 5232, 4129, 3884],
      70: [18237, 10252, 8084, 7056, 6628, 6268, 6098, 4665, 4502]}
T3 = {0: [1] * 9, 1: [35, 5, 7, 2, 2, 2, 2, 2, 2], 2: [35, 22, 20, 9, 3, 3, 3, 3, 3], 3: [35, 22, 20, 9, 3, 3, 3, 3, 3],
      4: [35, 22, 20, 9, 4, 4, 4, 4, 4], 5: [35, 22, 20, 9, 4, 4, 4, 4, 4], 6: [35, 22, 20, 9, 5, 5, 5, 5, 5]}
Mpow, Msmall = {}, {}
for line in open(sys.argv[1]):
    if line.startswith(("Mpow", "Msmall")):
        head, vals = line.split(":", 1)
        tag, kk = head.split()
        (Mpow if tag == "Mpow" else Msmall)[int(kk[2:])] = [int(v) for v in vals.split()]
bad = [(j, k, T2[j][i], Mpow[k][j]) for j in T2 for i, k in enumerate(ks) if Mpow[k][j] != T2[j][i]]
print(f"Table 2 (d=10^j, 15 rows x 9 columns): {135 - len(bad)}/135 match; mismatches (j,k,paper,ours): {bad}")
bad3 = [(d, k, T3[d][i], Msmall[k][d]) for d in T3 for i, k in enumerate(ks) if Msmall[k][d] != T3[d][i]]
print(f"Table 3 (d=0..6): {63 - len(bad3)}/63 match; mismatches: {bad3}")
# Table 2 row d = 0 (all 1) is the d = 0 row of Table 3.
