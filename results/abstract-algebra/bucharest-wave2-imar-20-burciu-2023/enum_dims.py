"""Dimension test for simple perfect integral modular categories (answer.md, Step 4).

For every N in [2, NMAX) this checks whether N - 1 can be written as a sum of
squares d^2 with d > 1, d^2 | N, d^2 < N and d NOT a prime power (Lemma A).
A simple, perfect, integral modular category of FPdim N would give such a
representation (the non-unit simple objects).  Output: the list of N that pass.
Also reports which N pass the weaker test that allows prime-power d (control).
Usage: python -I enum_dims.py [NMAX]   (default 3600)
"""
import sys


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def nprimes(d):
    return len(factor(d))


def representable(target, parts):
    # unbounded coin problem: can target be written as sum of parts?
    ok = [False] * (target + 1)
    ok[0] = True
    for c in parts:
        for v in range(c, target + 1):
            if ok[v - c]:
                ok[v] = True
    return ok[target]


def run(nmax):
    strict, weak = [], []
    for N in range(2, nmax):
        ds = [d for d in range(2, int(N ** 0.5) + 1) if N % (d * d) == 0 and d * d < N]
        if representable(N - 1, [d * d for d in ds]):
            weak.append(N)
        ds2 = [d for d in ds if nprimes(d) >= 2]
        if representable(N - 1, [d * d for d in ds2]):
            strict.append(N)
    return strict, weak


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3600
    strict, weak = run(nmax)
    print("NMAX", nmax)
    print("pass with non-prime-power dims only (Lemma A):", strict)
    print("control, any dims d>1 with d^2|N:", len(weak), "values, first 15:", weak[:15])
