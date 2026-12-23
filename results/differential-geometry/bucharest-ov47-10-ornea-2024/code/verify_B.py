r"""Certificate for Theorem B (OV Question 47.10), n >= 2.

psi(z) = |z|^2 - Re(z1^3)/|z| - Re(z1^6)/(16 |z|^4)   on C^n \ 0.

(1) Symbolic/numeric check that the hand-derived Levi form on |z| = 1,
      L(v) = D1 |c|^2 + A |w|^2 + Re(conj(c) w1 B),   v = c z + w, w ⟂ z,
    with D1 = 1 + 5/4 P + 1/2 P6, A = 1 + 1/2 P + 1/8 P6, B = 3/2 z1^2 + 3/4 z1^5,
    P = Re z1^3, P6 = Re z1^6, agrees with sympy's d^2 psi / dz_j dzbar_k.
(2) Exact-rational interval branch-and-bound proof that
      G(s,x) = D1*A - (9/16)(1-s^2) s^4 (1 + t x + t^2/4) > 0,   t = s^3,
    on [0,1] x [-1,1]  (s = |z1|, x = cos 3 arg z1).  With D1 >= 7/64, A >= 5/8 this gives
    positive-definiteness of the Levi form everywhere on C^n \ 0 (homogeneity).
(3) The sign certificate: psi(w^j e1) = -1/16 for the cube roots of unity w^j, and
    sum_j q(w^j e1) = 0 for every holomorphic quadratic q.
"""
from fractions import Fraction as Fr
import numpy as np, sympy as sp

# ---------- (1) Levi formula check, n = 3 ----------
n = 3
z = sp.symbols('z1:4'); w = sp.symbols('w1:4')
r = sum(z[j]*w[j] for j in range(n)); R = sp.sqrt(r)
psi = r - (z[0]**3 + w[0]**3)/(2*R) - (z[0]**6 + w[0]**6)/(32*r**2)
H = sp.Matrix(n, n, lambda j, k: sp.diff(psi, z[j], w[k]))
Hf = sp.lambdify((z, w), H, 'numpy')
rng = np.random.default_rng(7); maxerr = 0; minev = np.inf
for _ in range(3000):
    x = rng.normal(size=n) + 1j*rng.normal(size=n); x /= np.linalg.norm(x)
    M = np.array(Hf(tuple(x), tuple(x.conj())), dtype=complex)
    v = rng.normal(size=n) + 1j*rng.normal(size=n)
    num = np.real(v @ M @ v.conj())            # sum_jk H_jk v_j vbar_k
    c = np.vdot(x, v)                          # <v,z> = sum zbar_j v_j
    wv = v - c*x
    z1 = x[0]; P = np.real(z1**3); P6 = np.real(z1**6)
    D1 = 1 + 1.25*P + 0.5*P6; A = 1 + 0.5*P + P6/8; B = 1.5*z1**2 + 0.75*z1**5
    form = D1*abs(c)**2 + A*np.linalg.norm(wv)**2 + np.real(np.conj(c)*wv[0]*B)
    maxerr = max(maxerr, abs(num - form))
    minev = min(minev, np.linalg.eigvalsh((M + M.conj().T)/2)[0])
print(f"(1) max |sympy Levi - formula| = {maxerr:.2e};  min Levi eigenvalue on S^5 (sampled) = {minev:.5f}")

# ---------- (2) interval branch and bound, exact rationals ----------
class I:
    __slots__ = ('lo', 'hi')
    def __init__(s, lo, hi=None): s.lo = Fr(lo); s.hi = Fr(lo if hi is None else hi)
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o): return s + (-(o if isinstance(o, I) else I(o)))
    def __rsub__(s, o): return I(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        p = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]; return I(min(p), max(p))
    __rmul__ = __mul__

def G(s, x):
    t = s*s*s
    D1 = 1 + Fr(5, 4)*t*x + Fr(1, 2)*t*t*(2*x*x - 1)
    A = 1 + Fr(1, 2)*t*x + Fr(1, 8)*t*t*(2*x*x - 1)
    C = Fr(9, 16)*(1 - s*s)*s*s*s*s*(1 + t*x + Fr(1, 4)*t*t)
    return D1*A - C

def sq(a, b):  # interval x*x with correct lower bound
    lo, hi = Fr(a), Fr(b)
    if lo >= 0: return I(lo*lo, hi*hi)
    if hi <= 0: return I(hi*hi, lo*lo)
    return I(0, max(lo*lo, hi*hi))

def G_box(s0, s1, x0, x1):
    s = I(s0, s1); x = I(x0, x1)
    t = I(Fr(s0)**3, Fr(s1)**3)             # s >= 0, monotone
    xx = sq(x0, x1)
    D1 = 1 + Fr(5, 4)*t*x + Fr(1, 2)*t*t*(2*xx - 1)
    A = 1 + Fr(1, 2)*t*x + Fr(1, 8)*t*t*(2*xx - 1)
    s2 = I(Fr(s0)**2, Fr(s1)**2); s4 = I(Fr(s0)**4, Fr(s1)**4)
    C = Fr(9, 16)*(1 - s2)*s4*(1 + t*x + Fr(1, 4)*t*t)
    # use the analytic lower bounds D1 >= 7/64, A >= 5/8 to tighten the product
    D1 = I(max(D1.lo, Fr(7, 64)), D1.hi); A = I(max(A.lo, Fr(5, 8)), A.hi)
    return (D1*A - C).lo

stack = [(Fr(0), Fr(1), Fr(-1), Fr(1))]; boxes = 0; worst = None
while stack:
    s0, s1, x0, x1 = stack.pop(); boxes += 1
    lb = G_box(s0, s1, x0, x1)
    if lb > 0:
        worst = lb if worst is None else min(worst, lb); continue
    if s1 - s0 < Fr(1, 2**20): raise SystemExit(f"FAIL near s={s0}, x={x0}")
    sm, xm = (s0+s1)/2, (x0+x1)/2
    stack += [(s0, sm, x0, xm), (s0, sm, xm, x1), (sm, s1, x0, xm), (sm, s1, xm, x1)]
print(f"(2) G > 0 on [0,1]x[-1,1] certified with {boxes} boxes; min box lower bound = {float(worst):.5f}")
gs = min(float(G(Fr(i, 400), Fr(j, 200) - 1)) for i in range(401) for j in range(401))
print(f"    grid min of G = {gs:.5f}")

# ---------- (3) sign certificate ----------
om = sp.exp(2*sp.pi*sp.I/3)
vals = [sp.nsimplify(sp.simplify(psi.subs({z[0]: om**j, z[1]: 0, z[2]: 0, w[0]: sp.conjugate(om**j), w[1]: 0, w[2]: 0})))
        for j in range(3)]
print("(3) psi at cube roots of unity times e1:", vals,
      "; sum_j (w^j)^2 =", sp.simplify(sp.expand_complex(sum(om**(2*j) for j in range(3)))))
