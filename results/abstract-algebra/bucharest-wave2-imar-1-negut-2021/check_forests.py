"""Check of Theorem A on random quivers: for n = (1,...,1),
   dim B0|n (b0.py, specialised) = #lattice points of the cut polytope = #forests of the underlying
   multigraph (loops ignored) = [z^n] Exp[A_Q(1,z)] (kac.py, Hua's formula)
   and A_{Q,n}(1) = #spanning trees."""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b0, kac
from sympy import Symbol
from compare import exp_coeffs


def forests(I, arrows):
    E = [(i, j) for (i, j) in arrows if i != j]
    cnt = 0
    for r in range(len(E) + 1):
        for H in itertools.combinations(range(len(E)), r):
            par = list(range(I))
            def f(x):
                while par[x] != x:
                    x = par[x]
                return x
            ok = True
            for h in H:
                a, b = f(E[h][0]), f(E[h][1])
                if a == b:
                    ok = False
                    break
                par[a] = b
            cnt += ok
    return cnt


def spanning_trees(I, arrows):
    E = [(i, j) for (i, j) in arrows if i != j]
    cnt = 0
    for H in itertools.combinations(range(len(E)), I - 1):
        par = list(range(I))
        def f(x):
            while par[x] != x:
                x = par[x]
            return x
        ok = True
        for h in H:
            a, b = f(E[h][0]), f(E[h][1])
            if a == b:
                ok = False
                break
            par[a] = b
        cnt += ok
    return cnt


rnd = random.Random(2026)
T = Symbol('t')
bad = 0
for trial in range(40):
    I = rnd.choice([2, 3, 4])
    m = rnd.randint(0, 6)
    arrows = [(rnd.randrange(I), rnd.randrange(I)) for _ in range(m)]
    n = tuple([1] * I)
    A = kac.kac(I, arrows, n)
    A1 = {k: int(v.as_expr().subs(T, 1)) for k, v in A.items()}
    E = exp_coeffs(A1, n)
    d, nb, nr = b0.dim_B0_fast(n, arrows, seed=trial + 1)
    fo = forests(I, arrows)
    st = spanning_trees(I, arrows)
    ok = (d == nb == fo == E[n]) and A1[n] == st and nr == 0
    bad += not ok
    print(I, arrows, "dimB0", d, "basis", nb, "forests", fo, "Exp", E[n], "A(1)", A1[n], "trees", st, "ok" if ok else "FAIL")
print("failures:", bad)
