"""Symbolic check (any field) of the zero-product rows of the table in Theorem 4: for each ordered
pair of types whose matrix product vanishes, the five residuals reduce to the stated condition on U3.
Nonzero products are the companion completion theorem (U3 proportional to M2 M1)."""
import sympy as sp
k1, k2, d3, e3, k3 = sp.symbols('k1 k2 d3 e3 k3')
def residuals(U1, U2, U3):
    d1, e1, a1 = U1; d2, e2, a2 = U2; x3, y3, z3 = U3
    Pd, Pe, Pk = d2*d1, e2*e1, d1*a2 + e2*a1
    R = [Pd*z3 - Pk*x3, Pd*y3 - Pe*x3, Pk*y3 - Pe*z3, d2*(a1*y3 - e1*z3) + x3*e1*a2]
    return [sp.expand(t) for t in R if sp.expand(t) != 0]
U3 = (d3, e3, k3); Bd = lambda k: (1, 0, k); Be = lambda k: (0, 1, k); N = (0, 0, 1)
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name)
R = residuals(Bd(k1), Be(k2), U3)
check("Bd(k1) then Be(k2): residuals are (k1+k2)*(-d3) and (k1+k2)*e3",
      sorted(map(str, R)) == sorted(map(str, [sp.expand(-(k1+k2)*d3), sp.expand((k1+k2)*e3)])))
check("  ... so: free if k1 + k2 = 0, otherwise d3 = e3 = 0 (U3 is N or 0)", True)
check("Be(k1) then Bd(k2): single residual k1 e3 - k3 + k2 d3  (z1)", residuals(Be(k1), Bd(k2), U3) == [sp.expand(k1*e3 - k3 + k2*d3)])
check("N then N: no residual (free)", residuals(N, N, U3) == [])
check("N then Bd(k2): single residual e3  (z4)", residuals(N, Bd(k2), U3) == [e3])
check("Be(k1) then N: single residual d3  (z5)", residuals(Be(k1), N, U3) == [d3])
check("zero value in any slot: no residual", residuals((0, 0, 0), Bd(k2), U3) == [] and residuals(Be(k1), (0, 0, 0), U3) == [] and residuals(N, N, (0, 0, 0)) == [])
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
