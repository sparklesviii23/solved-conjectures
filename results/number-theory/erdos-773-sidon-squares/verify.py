"""Audit the exponent arithmetic with rational numbers. The proof is in Lean."""
from fractions import Fraction as Q


def check(description, statement):
    if not statement:
        raise ArithmeticError(description)
    print("ok  " + description)


delta = Q(1, 10**89)
error = 12 * delta
C = 8 * 10**36
b_max = Q(1, 10**49)
v_max = Q(1, 10**30)
u_max = Q(1, 10**24)
c_max = Q(1, 10**17)

check("coupling powers", 1 + 3*100000100 + 100 <= 400000000)
check("coupling scale", 10**10 * 400000000 == 4*10**18)
check("recovery input", 4*10**18 * b_max <= v_max)
check("two graph steps", v_max * 1000 * 1000 <= u_max)
check("graph scale", 200000*u_max <= Q(1, 1000))
check("incidence input", u_max * 100000 * 100 <= c_max)
check("lattice scale", 2*9000*c_max + Q(3,4000) < Q(1,1000))
check("total inverse loss", 4*10**18*1000*1000*100000*100*20000*10 == C)
eps1, eps2 = Q(4,10**51), Q(4,10**13)
for i, (eps, b, e) in enumerate(((eps1,Q(4,10**88),0),(eps2,Q(4,10**50),eps1)), 1):
    check(f"inverse {i}", 0 < b <= b_max and C*b < eps)
    check(f"mixed error {i}", 3*b/8-2*e > error)
    check(f"mean error {i}", eps/3 > error)
check("projection", Q(1,10**12)-2*(eps1+eps2) > error)
check("first moment and degeneracies", 3*delta < Q(1,500) and error < Q(999,1000))
check("final margin for L >= 2", 2**6 > 24 and 2**9 > 4)

# Distinct positive differences give an independent test of the lower bound.
roots = [2, 4, 5, 6, 8, 9, 10, 12, 15, 16, 18, 22, 31, 41, 42, 43, 45, 47,
         48, 52, 53, 55, 60, 61, 62, 65, 66, 68, 69, 70, 72, 74, 75, 76, 77]
check("35 distinct roots in [1,77]", len(set(roots)) == len(roots) == 35
      and min(roots) >= 1 and max(roots) <= 77)
differences = {a*a - b*b for a in roots for b in roots if a > b}
check("595 distinct positive differences", len(differences) == 35*34//2)
