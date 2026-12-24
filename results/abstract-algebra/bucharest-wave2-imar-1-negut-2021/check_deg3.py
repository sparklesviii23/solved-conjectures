"""Checks of Theorems B, C, D (degrees 2e_i, 3e_i, 2e_i+e_j) on a grid of quivers:
  dim B0 (b0.py, specialised)  vs  closed form  vs  [z^n] Exp[A_Q(1,z)] with A from kac.py (Hua),
and the symbolic values A_{3e}(1) = g(2g-1), A_{2e_0+e_1}(1) = m(4g+m-1)/2 from hua_symbolic.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b0, kac
from sympy import Symbol
from compare import exp_coeffs

T = Symbol('t')
bad = 0
# one vertex, g loops, n = 2, 3
for g in range(0, 9):
    arrows = [(0, 0)] * g
    A = kac.kac(1, arrows, (3,))
    A1 = {k: int(v.as_expr().subs(T, 1)) for k, v in A.items()}
    E = exp_coeffs(A1, (3,))
    d2 = b0.dim_B0_fast((2,), arrows, seed=g + 1)[0]
    d3, n3, _ = b0.dim_B0_fast((3,), arrows, seed=g + 1)
    ok = (d2 == g + 1 == E[(2,)]) and (d3 == 2 * g * g + 1 == E[(3,)]) and A1[(3,)] == g * (2 * g - 1) \
        and n3 == 2 * g * g + 2 * g + 1
    bad += not ok
    print(f"g={g}: dimB0|2={d2} Exp={E[(2,)]} | dimB0|3={d3} 2g^2+1={2*g*g+1} Exp={E[(3,)]} basis={n3} A3(1)={A1[(3,)]} {'ok' if ok else 'FAIL'}")
# two vertices: g loops at 0, h loops at 1, a arrows 0->1, b arrows 1->0, n = (2,1)
for g in range(0, 3):
    for h in range(0, 2):
        for a in range(0, 4):
            for b in range(0, 4 - a):
                arrows = [(0, 0)] * g + [(1, 1)] * h + [(0, 1)] * a + [(1, 0)] * b
                m = a + b
                A = kac.kac(2, arrows, (2, 1))
                A1 = {k: int(v.as_expr().subs(T, 1)) for k, v in A.items()}
                E = exp_coeffs(A1, (2, 1))
                d, nb, _ = b0.dim_B0_fast((2, 1), arrows, seed=7 + g + 3 * a + 11 * b)
                Nf = (2 * m + 1) * (g + 1) + (m * m - m) // 2
                ok = (nb == Nf) and (d == Nf - m == E[(2, 1)]) and A1[(2, 1)] * 2 == m * (4 * g + m - 1)
                bad += not ok
                print(f"g={g} h={h} a={a} b={b}: basis={nb} N={Nf} dimB0={d} Exp={E[(2,1)]} A21(1)={A1[(2,1)]} {'ok' if ok else 'FAIL'}")
print("failures:", bad)
