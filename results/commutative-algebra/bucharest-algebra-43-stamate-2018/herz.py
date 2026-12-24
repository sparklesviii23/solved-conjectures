"""herz.py -- structure of H = <A, A+d>, |A| = 3: gcd g of A, Herzog relation matrix of
B = A/g (c_i b_i = r_ij b_j + r_ik b_k with c_i minimal), and for each i the least k with
k (a_i + d) in <A> plus one representation.  Input lines: a1 a2 a3 d."""
import sys
from math import gcd


def reps(x, gens):
    """all representations of x as nonneg combination of gens (3 gens)"""
    out = []
    a, b, c = gens
    for i in range(x // a + 1):
        y = x - i * a
        for j in range(y // b + 1):
            z = y - j * b
            if z % c == 0:
                out.append((i, j, z // c))
    return out


def herzog(B):
    res = []
    for i in range(3):
        others = [B[j] for j in range(3) if j != i]
        k = 1
        while True:
            x = k * B[i]
            found = None
            for p in range(x // others[0] + 1):
                if (x - p * others[0]) % others[1] == 0:
                    found = (p, (x - p * others[0]) // others[1])
                    break
            if found:
                res.append((k, found))
                break
            k += 1
    return res


for line in sys.stdin:
    v = [int(x) for x in line.split()]
    if len(v) < 4:
        continue
    A, d = v[:3], v[3]
    g = gcd(gcd(A[0], A[1]), A[2])
    B = [x // g for x in A]
    hz = herzog(B)
    kk = []
    for i in range(3):
        k = 1
        while True:
            r = reps(k * (A[i] + d), A)
            if r:
                kk.append((k, r[0]))
                break
            k += 1
    print("A", A, "d", d, "g", g, "B", B, "herzog", hz, "d-rel", kk)
