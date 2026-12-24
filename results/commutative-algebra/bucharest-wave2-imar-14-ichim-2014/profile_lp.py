# Profile-graded necessary condition for joins of discrete sets.
# G = P_{a_1} * ... * P_{a_r} (faces: at most one vertex from each block), D = Alexander dual of G, I_D = product of the
# squarefree Veronese ideals I_{a_i, a_i - 1} in disjoint blocks, n = sum a_i.
# By Lemma D: sdepth(I_D) = n - b(G), sdepth(S/I_D) = n - b(Uhat), Uhat = non-faces of G.
# A partition of a symmetric poset induces nonnegative integers N[f,g] (number of intervals with bottom profile f and
# top profile g, profile = block sizes) with  sum_{f<=x<=g} N[f,g] prod_i C(g_i-f_i, x_i-f_i) = #elements of profile x.
# Infeasibility of this integer program with all |f| <= beta proves b > beta.  (Feasibility proves nothing.)
# Usage: python -I profile_lp.py a1 a2 ... ar
import sys, itertools
from math import comb, prod
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
a = [int(x) for x in sys.argv[1:]]; r = len(a)
profiles = list(itertools.product(*[range(ai + 1) for ai in a]))
def count(x): return prod(comb(ai, xi) for ai, xi in zip(a, x))
def feasible(member, beta):
    P = [x for x in profiles if member(x)]
    idx = {x: i for i, x in enumerate(P)}
    var = []
    for f in P:
        if sum(f) > beta: continue
        for g in P:
            if all(fi <= gi for fi, gi in zip(f, g)):
                # interval must lie in the poset: check all profiles between (posets here are up- or down-sets)
                var.append((f, g))
    if not var: return 2, 0
    A = np.zeros((len(P), len(var)))
    for j, (f, g) in enumerate(var):
        for x in itertools.product(*[range(fi, gi + 1) for fi, gi in zip(f, g)]):
            if x not in idx: break
            A[idx[x], j] += prod(comb(gi - fi, xi - fi) for fi, gi, xi in zip(f, g, x))
        else:
            continue
        A[:, j] = 0; A[0, j] = 1e9  # interval leaves the poset: disable
    b = np.array([count(x) for x in P], dtype=float)
    res = milp(c=np.zeros(len(var)), constraints=LinearConstraint(A, b, b), integrality=np.ones(len(var)),
               bounds=Bounds(0, np.inf), options={"time_limit": 600})
    return res.status, len(var)
inG = lambda x: all(xi <= 1 for xi in x)
inU = lambda x: not inG(x)
n = sum(a)
print("blocks", a, "n =", n, " prod(1+1/a_i) =", round(prod(1 + 1 / ai for ai in a), 4))
for name, mem in (("G (faces)", inG), ("Uhat (non-faces)", inU)):
    for beta in range(0, r + 2):
        st, nv = feasible(mem, beta)
        print("  %-17s bottoms <= %d : %s (%d vars)" % (name, beta, {0: "feasible", 2: "INFEASIBLE", 1: "time limit"}.get(st, st), nv))
        if st == 0: break
