"""Compare dim B_0|n (b0.py: random specialisations of q, t_e mod the primes 524287, 524269, and for
basis size <= 600 also mod 2^31-1 with a second elimination routine)
with the coefficient of z^n in Exp[A_Q(1, z)] (kac.py, Hua's formula).
usage: python -I compare.py NAME
"""
import sys, itertools, json, time
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b0, kac
from sympy import Symbol

QUIVERS = {
    # name: (number of vertices, arrows, max dimension vector, extra explicit list or None)
    "jordan":       (1, [(0, 0)], (7,)),
    "2loop":        (1, [(0, 0), (0, 0)], (5,)),
    "3loop":        (1, [(0, 0), (0, 0), (0, 0)], (5,)),
    "A2":           (2, [(0, 1)], (4, 4)),
    "kronecker":    (2, [(0, 1), (0, 1)], (4, 4)),
    "cyclic2":      (2, [(0, 1), (1, 0)], (4, 4)),
    "loop_arrow":   (2, [(0, 0), (0, 1)], (3, 3)),
    "3kronecker":   (2, [(0, 1)] * 3, (3, 3)),
    "4kronecker":   (2, [(0, 1)] * 4, (3, 3)),
    "A3":           (3, [(0, 1), (1, 2)], (2, 2, 2)),
    "A3_sink":      (3, [(0, 1), (2, 1)], (2, 2, 2)),
    "cyclic3":      (3, [(0, 1), (1, 2), (2, 0)], (2, 2, 2)),
    "loop_2cycle":  (2, [(0, 0), (0, 1), (1, 0)], (3, 3)),
    "2loops_arrow": (2, [(0, 0), (0, 0), (0, 1)], (3, 2)),
    "loop_loop_arrow": (2, [(0, 0), (1, 1), (0, 1)], (3, 3)),
    "double_2cycle": (2, [(0, 1), (0, 1), (1, 0)], (3, 3)),
}


def exp_coeffs(A1, N):
    """coefficients of prod_n (1 - z^n)^{-A1[n]} up to box N"""
    I = len(N)
    box = list(itertools.product(*[range(x + 1) for x in N]))
    C = {b: 0 for b in box}
    C[tuple([0] * I)] = 1
    for m, a in sorted(A1.items()):
        if a == 0:
            continue
        # multiply by (1 - z^m)^{-a}: apply a times 1/(1 - z^m)
        for _ in range(a):
            for b in sorted(box):  # increasing lexicographic, so C[b - m] already updated
                bm = tuple(x - y for x, y in zip(b, m))
                if all(x >= 0 for x in bm):
                    C[b] += C[bm]
    return C


def main(name, maxdeg=None):
    I, arrows, N = QUIVERS[name]
    if maxdeg:
        N = tuple(maxdeg)
    A = kac.kac(I, arrows, N)
    A1 = {}
    for n, v in A.items():
        assert v.denom.degree() <= 0
        val = v.as_expr().subs(Symbol('t'), 1)
        A1[n] = int(val)
    E = exp_coeffs(A1, N)
    print(f"# quiver {name}: vertices {I}, arrows {arrows}")
    print("n | A_Q,n(t) | A_Q,n(1) | Exp coeff | dim B0 (spec 1) | dim B0 (spec 2) | basis size | match")
    allok = True
    for n in sorted(E, key=lambda b: (sum(b), b)):
        if sum(n) == 0:
            continue
        t0 = time.time()
        d1, nb, nr = b0.dim_B0_fast(n, arrows, seed=1, p=524287)
        d2, _, _ = b0.dim_B0_fast(n, arrows, seed=2, p=524269)
        if nb <= 600:   # third check: independent elimination code, prime 2^31 - 1
            b0.P = 2147483647
            d3, _, _ = b0.dim_B0(n, arrows, seed=3)
            if d3 != d1:
                print("WARNING: third check differs", d3)
                d2 = -1
        ok = (d1 == d2 == E[n])
        allok &= ok
        print(f"{n} | {A[n].as_expr()} | {A1[n]} | {E[n]} | {d1} | {d2} | {nb} | {'yes' if ok else 'NO'}  ({time.time()-t0:.1f}s)", flush=True)
    print("ALL MATCH" if allok else "MISMATCH FOUND")


if __name__ == "__main__":
    md = json.loads(sys.argv[2]) if len(sys.argv) > 2 else None
    main(sys.argv[1], md)
