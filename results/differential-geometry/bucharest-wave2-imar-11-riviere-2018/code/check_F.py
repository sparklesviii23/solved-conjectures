"""Task 2: numerical checks of the explicit function F (cantor_bump.py).

Replay: python -I check_F.py M p q
(lam = p/q; defaults 3 1 4).  Writes nothing; print goes to logs/ via run_all.sh.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from cantor_bump import CantorBump, R1, R2

M = int(sys.argv[1]) if len(sys.argv) > 1 else 3
lam = (int(sys.argv[2]) / int(sys.argv[3])) if len(sys.argv) > 3 else 0.25
KMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 10
cb = CantorBump(M, lam)
N = cb.N
rng = np.random.default_rng(20261223)
b = cb.analytic_bounds()
print(f"M={M} lam={lam} N={N} r1={R1} r2={R2}  target dim log M/log(1/lam) = {np.log(M)/np.log(1/lam):.6f}")
print(f"smoothstep constants: max|S'|={b['S1']:.6f} max|S''|={b['S2']:.6f}")
print(f"analytic bounds: sup F <= {b['fmax']:.6g}, sup|grad F| <= {b['grad']:.6g}, sup||D2F||_op <= {b['hess']:.6g}")
ALL_OK = True


def opnorm(H):
    return np.max(np.abs(np.linalg.eigvalsh(H)), axis=-1)


def random_digit_path(k):
    return rng.integers(0, N, size=k)


def child_box(digits, a, k):
    """sup-norm box = support of beta for the stage-k child with label a of the square with digits."""
    C = cb.point_from_digits(np.array([list(digits) + [a]]))[0]
    side = lam**k
    g = cb.gap(k)
    return C - R2 * g, C + side + R2 * g


# 0. brute force: sum over ALL squares of stages <= KB (no tree descent) ---------------------------
from cantor_bump import plateau
KB = 3 if N <= 9 else 2
print(f"\n[0] brute-force sum over all {sum(N**k for k in range(1, KB+1))} squares of stages <= {KB} vs tree evaluator;"
      " count of non-locally-constant terms per point")
P0 = np.vstack([rng.random((20000, 2)) * 1.2 - 0.1,
                cb.point_from_digits(rng.integers(0, N, size=(20000, KB))) + lam**KB * (rng.random((20000, 2)) * 1.6 - 0.3)])
Fb = np.zeros(len(P0)); Gb = np.zeros((len(P0), 2)); Hb = np.zeros((len(P0), 2, 2))
ntrans = np.zeros(len(P0), dtype=int)
nsupp = np.zeros((len(P0), KB + 1), dtype=int)
for k in range(1, KB + 1):
    idx = np.arange(N**k)
    dg = np.stack([(idx // N**(k - 1 - j)) % N for j in range(k)], axis=1)
    Cs = cb.point_from_digits(dg)
    a_s = dg[:, -1]
    g = cb.gap(k)
    for C, a in zip(Cs, a_s):
        p1, d1, dd1 = plateau(P0[:, 0], C[0], C[0] + lam**k, g)
        p2, d2, dd2 = plateau(P0[:, 1], C[1], C[1] + lam**k, g)
        beta = p1 * p2
        c = a * lam ** (2 * k)
        Fb += c * beta
        Gb[:, 0] += c * d1 * p2; Gb[:, 1] += c * p1 * d2
        Hb[:, 0, 0] += c * dd1 * p2; Hb[:, 1, 1] += c * p1 * dd2
        Hb[:, 0, 1] += c * d1 * d2; Hb[:, 1, 0] += c * d1 * d2
        ntrans += ((beta > 0) & (beta < 1)).astype(int)
        nsupp[:, k] += (beta > 0).astype(int)
Ft, Gt, Ht = cb.evaluate(P0, KB)
e0 = max(np.max(np.abs(Fb - Ft)), np.max(np.abs(Gb - Gt)) / b["grad"], np.max(np.abs(Hb - Ht)) / b["hess"])
print(f"    max discrepancy (F; grad/bound; Hessian/bound) = {e0:.2e}; max #transition terms at a point = {ntrans.max()};"
      f" max #stage-k supports containing a point = {nsupp.max()}")
ok = e0 < 1e-12 and ntrans.max() <= 1 and nsupp.max() <= 1
ALL_OK &= ok
print("    PASS" if ok else "    FAIL")

# 1. finite-difference validation of the analytic derivatives -------------------------------
print("\n[1] finite-difference check of grad and Hessian (central differences, points in transition zones)")
maxrel_g = maxrel_h = 0.0
for k in range(1, 5):
    digits = list(random_digit_path(k - 1))
    lo, hi = child_box(digits, N - 1, k)
    w = (R2 - R1) * cb.gap(k)
    pts = lo + (hi - lo) * rng.random((400, 2))
    F, G, H, st = cb.evaluate(pts, k + 2, return_stage=True)
    pts = pts[(st == k)][:100]
    h = w * 1e-4
    F, G, H = cb.evaluate(pts, k + 2)
    for d in range(2):
        e = np.zeros(2); e[d] = h
        Fp, Gp, _ = cb.evaluate(pts + e, k + 2)
        Fm, Gm, _ = cb.evaluate(pts - e, k + 2)
        gfd = (Fp - Fm) / (2 * h)
        hfd = (Gp - Gm) / (2 * h)
        scale_g = np.max(np.abs(G)) + 1e-300
        scale_h = np.max(np.abs(H)) + 1e-300
        maxrel_g = max(maxrel_g, np.max(np.abs(gfd - G[:, d])) / scale_g)
        maxrel_h = max(maxrel_h, np.max(np.abs(hfd - H[:, :, d])) / scale_h)
print(f"    max relative FD error: grad {maxrel_g:.2e}, Hessian {maxrel_h:.2e}")
ok = maxrel_g < 1e-5 and maxrel_h < 1e-5
ALL_OK &= ok
print("    PASS" if ok else "    FAIL")

# 2a. uniform grid on [-0.1,1.1]^2, sup ||D2 F_K|| for K = 1..8 --------------------------------
print("\n[2a] uniform 1200x1200 grid on [-0.1,1.1]^2: sup ||D^2 F_K||_op and sup |grad F_K|")
t = np.linspace(-0.1, 1.1, 1200)
X, Y = np.meshgrid(t, t)
P = np.column_stack([X.ravel(), Y.ravel()])
prev = None
for K in range(1, 9):
    F, G, H = cb.evaluate(P, K)
    hs = float(np.max(opnorm(H)))
    gs = float(np.max(np.linalg.norm(G, axis=1)))
    print(f"    K={K}: sup||D2F_K|| = {hs:.6g}  sup|grad F_K| = {gs:.6g}  sup F_K = {np.max(F):.6g}")
    ok = hs <= b["hess"] * (1 + 1e-9) and gs <= b["grad"] * (1 + 1e-9) and np.max(F) <= b["fmax"] + 1e-12
    ALL_OK &= ok

# 2b. zoomed grids at each stage: transition zone of the label-(N-1) child of a random stage-(k-1) square
print(f"\n[2b] zoomed 700x700 grids over the support box of a stage-k child (label N-1 and a random label),"
      f" F_K with K = {KMAX}")
per_stage = []
for k in range(1, KMAX + 1):
    digits = list(random_digit_path(k - 1))
    row = []
    for a in (N - 1, int(rng.integers(1, N))):
        lo, hi = child_box(digits, a, k)
        tx = np.linspace(lo[0], hi[0], 700)
        ty = np.linspace(lo[1], hi[1], 700)
        X, Y = np.meshgrid(tx, ty)
        P = np.column_stack([X.ravel(), Y.ravel()])
        F, G, H, st = cb.evaluate(P, KMAX, return_stage=True)
        nh = opnorm(H)
        row.append((a, float(np.max(nh)), float(np.max(nh[st == k])) if np.any(st == k) else 0.0,
                    float(np.max(nh[st > k])) if np.any(st > k) else 0.0))
    per_stage.append(row[0][2])
    print(f"    stage {k:2d}: label {row[0][0]:3d}: sup={row[0][1]:.6g} (own annulus {row[0][2]:.6g}, deeper {row[0][3]:.6g});"
          f" label {row[1][0]:3d}: sup={row[1][1]:.6g}")
    ALL_OK &= row[0][1] <= b["hess"] * (1 + 1e-9)
per_stage = np.array(per_stage)
spread = (per_stage.max() - per_stage.min()) / per_stage.max()
print(f"    measured sup over all stages = {per_stage.max():.6g}; relative spread across stages = {spread:.2e}"
      f"; analytic bound = {b['hess']:.6g} (ratio {per_stage.max()/b['hess']:.3f})")
ALL_OK &= spread < 2e-2

# 3. Cantor points: F = f, grad F = 0, D2F = 0 ------------------------------------------------
print("\n[3] Cantor points (lower-left corners of stage-L squares, i.e. digits then zeros)")
for L in (1, 3, 6, KMAX):
    dg = rng.integers(0, N, size=(2000, L))
    e = cb.point_from_digits(dg)
    f = cb.f_from_digits(dg)
    F, G, H = cb.evaluate(e, KMAX + 4)
    err = float(np.max(np.abs(F - f)))
    gmax = float(np.max(np.abs(G)))
    hmax = float(np.max(np.abs(H)))
    print(f"    L={L:2d}: max|F-f| = {err:.2e}, max|grad F| = {gmax:.2e}, max|D2F| = {hmax:.2e}")
    ALL_OK &= err < 1e-14 and gmax == 0.0 and hmax == 0.0

print("\n[3b] generic points of E (16 random digits; truncation K=16): |F - f| vs tail bound")
dg = rng.integers(0, N, size=(2000, 16))
e = cb.point_from_digits(dg)
F, G, H = cb.evaluate(e, 16)
print(f"    max|F_16 - f_16| = {np.max(np.abs(F - cb.f_from_digits(dg))):.2e}, max|grad| = {np.max(np.abs(G)):.2e}")
ALL_OK &= np.max(np.abs(G)) == 0.0

# 4. C^{1,1} near E: |grad F(e + delta u)| <= B delta ; Lipschitz quotient of grad F -----------------
print("\n[4] C^{1,1} checks: |grad F(e+d)|/|d| and |grad F(x)-grad F(y)|/|x-y| over many scales")
dg = rng.integers(0, N, size=(4000, 14))
e = cb.point_from_digits(dg)
worst1 = 0.0
for s_exp in range(1, 12):
    r = lam**s_exp * rng.random(4000)
    ang = 2 * np.pi * rng.random(4000)
    d = np.column_stack([r * np.cos(ang), r * np.sin(ang)])
    _, G, _ = cb.evaluate(e + d, 16)
    q = np.linalg.norm(G, axis=1) / np.linalg.norm(d, axis=1)
    worst1 = max(worst1, float(np.max(q)))
x = cb.point_from_digits(rng.integers(0, N, size=(4000, 14))) + 0.02 * (rng.random((4000, 2)) - 0.5)
worst2 = 0.0
for s_exp in range(0, 12):
    r = lam**s_exp * rng.random(4000) * 0.3
    ang = 2 * np.pi * rng.random(4000)
    d = np.column_stack([r * np.cos(ang), r * np.sin(ang)])
    _, G1, _ = cb.evaluate(x, 16)
    _, G2, _ = cb.evaluate(x + d, 16)
    q = np.linalg.norm(G1 - G2, axis=1) / np.linalg.norm(d, axis=1)
    worst2 = max(worst2, float(np.max(q)))
print(f"    sup |grad F(e+d)|/|d| = {worst1:.6g};  sup Lipschitz quotient of grad F = {worst2:.6g};  bound {b['hess']:.6g}")
ALL_OK &= worst1 <= b["hess"] * (1 + 1e-9) and worst2 <= b["hess"] * (1 + 1e-9)

print("\nALL CHECKS PASS" if ALL_OK else "\nSOME CHECK FAILED")
sys.exit(0 if ALL_OK else 1)
