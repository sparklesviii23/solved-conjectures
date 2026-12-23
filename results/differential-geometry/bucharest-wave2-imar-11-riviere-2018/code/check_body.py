"""Tasks 3-4: the convex body K with support function h(z) = R|z| + eps |z| F(c + v/rho), v = (z1,z2)/z3 (z3 > 0),
h(-z) = h(z), h = R|z| where F(c + v/rho) = 0.  Checks convexity, double normals over Cantor directions,
their lengths, and the box dimension of the computed length set.

Replay: python -I check_body.py M p q L
(lam = p/q, L = depth of the Cantor directions used for the length set).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from cantor_bump import CantorBump, R1, R2

M = int(sys.argv[1]) if len(sys.argv) > 1 else 3
lam = (int(sys.argv[2]) / int(sys.argv[3])) if len(sys.argv) > 3 else 0.25
L = int(sys.argv[4]) if len(sys.argv) > 4 else 6
KTR = L + 6  # truncation depth of F used in the body
cb = CantorBump(M, lam)
N = cb.N
rng = np.random.default_rng(7)
b = cb.analytic_bounds()
RHO = 1.0
CEN = np.array([0.5, 0.5])
g1 = cb.gap(1)
V2 = 2 * RHO**2 * (0.5 + R2 * g1) ** 2  # |v|^2 on the support of F(c + v/rho)
G1 = b["grad"] / RHO
B2 = b["hess"] / RHO**2
BG = b["fmax"] + 2 * (1 + V2) * G1 + (1 + V2) ** 2 * B2 + 2 * (1 + V2) ** 1.5 * G1
R = 1.0
EPS = 0.99 / BG  # analytic sufficient condition: R > eps * BG
ALL_OK = True
print(f"M={M} lam={lam} N={N}; chart v = rho (x - c), rho={RHO}, c={CEN.tolist()}, |v|^2 <= {V2:.4f}")
print(f"analytic: sup|D2F| <= {b['hess']:.6g}, sup|grad F| <= {b['grad']:.6g}, sup F <= {b['fmax']:.6g}")
print(f"analytic bound on ||D2 G|| at unit z (G = |z| F(c+v/rho)): BG = {BG:.6g}")
print(f"body: R = {R}, eps = 0.99/BG = {EPS:.6e}")


def G_derivs(z, K, eps=EPS):
    """h, grad h, Hessian h at points z (n,3) (any z != 0)."""
    z = np.atleast_2d(z).astype(float)
    sgn = np.where(z[:, 2] < 0, -1.0, 1.0)
    zz = z * sgn[:, None]  # reflect to upper half space (h even)
    r = np.linalg.norm(zz, axis=1)
    u = zz / r[:, None]
    h = R * r
    gr = R * u
    I3 = np.eye(3)
    D2r = (I3[None] - u[:, :, None] * u[:, None, :]) / r[:, None, None]
    H = R * D2r
    t = zz[:, 2]
    up = t > 1e-12
    v = np.zeros((len(z), 2))
    v[up] = zz[up, :2] / t[up, None]
    x = CEN + v / RHO
    inbox = up & np.all((x > -1.0) & (x < 2.0), axis=1)
    if np.any(inbox):
        F, gF, hF = cb.evaluate(x[inbox], K)
        gF = gF / RHO
        hF = hF / RHO**2
        tt = t[inbox]
        vv = v[inbox]
        rr = r[inbox]
        n = len(tt)
        J = np.zeros((n, 2, 3))
        J[:, 0, 0] = 1.0 / tt
        J[:, 1, 1] = 1.0 / tt
        J[:, :, 2] = -vv / tt[:, None]
        JtgF = np.einsum("nij,ni->nj", J, gF)
        ui = u[inbox]
        gG = F[:, None] * ui + rr[:, None] * JtgF
        D2v = np.zeros((n, 2, 3, 3))
        for i in range(2):
            D2v[:, i, i, 2] = -1.0 / tt**2
            D2v[:, i, 2, i] = -1.0 / tt**2
            D2v[:, i, 2, 2] = 2.0 * vv[:, i] / tt**2  # d^2(z_i/z_3)/dz_3^2 = 2 z_i/z_3^3 = 2 v_i/z_3^2
        HG = (F[:, None, None] * D2r[inbox]
              + ui[:, :, None] * JtgF[:, None, :] + JtgF[:, :, None] * ui[:, None, :]
              + rr[:, None, None] * (np.einsum("nai,nab,nbj->nij", J, hF, J)
                                     + np.einsum("na,naij->nij", gF, D2v)))
        h[inbox] += eps * rr * F
        gr[inbox] += eps * gG
        H[inbox] += eps * HG
    gr = gr * sgn[:, None]  # grad h is odd
    return h, gr, H


def tangent_hessian(z, K, eps=EPS):
    h, gr, H = G_derivs(z, K, eps)
    u = z / np.linalg.norm(z, axis=1)[:, None]
    a = np.where(np.abs(u[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - np.sum(a * u, axis=1)[:, None] * u
    e1 /= np.linalg.norm(e1, axis=1)[:, None]
    e2 = np.cross(u, e1)
    B = np.stack([e1, e2], axis=2)  # (n,3,2)
    T = np.einsum("nia,nij,njb->nab", B, H, B)
    radial = np.linalg.norm(np.einsum("nij,nj->ni", H, u), axis=1)
    return np.linalg.eigvalsh(T), radial, h, gr


def dirs_from_x(x):
    v = RHO * (x - CEN)
    z = np.column_stack([v, np.ones(len(v))])
    return z / np.linalg.norm(z, axis=1)[:, None]


# [5] finite-difference validation of grad h and D2 h ---------------------------------------
print("\n[5] finite-difference check of grad h and D2 h at directions over transition zones")
pts = []
for k in range(1, 5):
    dg = list(rng.integers(0, N, size=k - 1)) + [N - 1]
    C = cb.point_from_digits(np.array([dg]))[0]
    gk = cb.gap(k)
    pts.append(C - R2 * gk + (lam**k + 2 * R2 * gk) * rng.random((60, 2)))
z0 = dirs_from_x(np.vstack(pts)) * (1 + rng.random((240, 1)))
z0[::2] *= -1  # also test the antipodal cap
# truncation for the FD test: the step must be << transition width of the deepest stage present,
# and >> rounding; use the deepest stage <= 5 whose transition width is >= 1e-6
KFD = max(k for k in range(1, 6) if (R2 - R1) * cb.gap(k) >= 1e-6)


def eps_part(z):
    """G-part only (eps = 1, R-part subtracted exactly), F truncated at stage KFD."""
    h, g, H = G_derivs(z, KFD, eps=1.0)
    r = np.linalg.norm(z, axis=1)
    u = z / r[:, None]
    return (h - R * r, g - R * u,
            H - R * (np.eye(3)[None] - u[:, :, None] * u[:, None, :]) / r[:, None, None])


h0, g0, H0 = eps_part(z0)
md = 3e-4 * (R2 - R1) * cb.gap(KFD) * RHO
eg = eh = 0.0
for d in range(3):
    e = np.zeros(3); e[d] = md
    hp, gp, _ = eps_part(z0 + e)
    hm, gm, _ = eps_part(z0 - e)
    eg = max(eg, np.max(np.abs((hp - hm) / (2 * md) - g0[:, d])) / np.max(np.abs(g0)))
    eh = max(eh, np.max(np.abs((gp - gm) / (2 * md) - H0[:, :, d])) / np.max(np.abs(H0)))
print(f"    max relative FD error of the G-part: grad {eg:.2e}, Hessian {eh:.2e}")
ok = eg < 1e-5 and eh < 1e-4
ALL_OK &= ok
print(f"    (F truncated at stage {KFD}, step {md:.2e})")
print("    PASS" if ok else "    FAIL")

# [6] convexity: min eigenvalue of D2h on u-perp ------------------------------------------------
print("\n[6] convexity of h: eigenvalues of D2h restricted to u-perp at unit u")
samples = []
t = np.linspace(-0.05, 1.05, 900)
X, Y = np.meshgrid(t, t)
samples.append(np.column_stack([X.ravel(), Y.ravel()]))
for k in range(1, KTR + 1):
    for rep in range(3):
        dg = list(rng.integers(0, N, size=k - 1)) + [N - 1 if rep == 0 else int(rng.integers(0, N))]
        C = cb.point_from_digits(np.array([dg]))[0]
        gk = cb.gap(k)
        tx = np.linspace(C[0] - R2 * gk, C[0] + lam**k + R2 * gk, 250)
        ty = np.linspace(C[1] - R2 * gk, C[1] + lam**k + R2 * gk, 250)
        X, Y = np.meshgrid(tx, ty)
        samples.append(np.column_stack([X.ravel(), Y.ravel()]))
xs = np.vstack(samples)
U = dirs_from_x(xs)
# directions outside the cap and on the antipodal cap
far = rng.normal(size=(20000, 3)); far /= np.linalg.norm(far, axis=1)[:, None]
U = np.vstack([U, -U[::7], far])
mins = []
maxdev = 0.0
maxrad = 0.0
for chunk in np.array_split(U, 40):
    ev, rad, h, gr = tangent_hessian(chunk, KTR)
    mins.append(ev[:, 0])
    maxdev = max(maxdev, float(np.max(np.abs(ev - R))))
    maxrad = max(maxrad, float(np.max(rad)))
mins = np.concatenate(mins)
need = maxdev / EPS  # measured sup ||D2 G|| on u-perp
print(f"    {len(U)} unit directions; min eigenvalue = {mins.min():.6f} (R = {R}); radial |D2h u| max = {maxrad:.2e}")
print(f"    measured sup ||D2G restricted to u-perp|| = {need:.6g} (analytic bound BG = {BG:.6g}, ratio {need/BG:.3f})")
print(f"    so eps up to R/{need:.6g} = {R/need:.3e} keeps h convex on these samples; used eps = {EPS:.3e}")
ok = mins.min() > 0 and maxrad < 1e-8
ALL_OK &= ok
print("    PASS" if ok else "    FAIL")
# sensitivity: eps = 1.5 R / measured must break convexity somewhere
ev_bad = np.concatenate([tangent_hessian(c, KTR, eps=1.5 * R / need)[0][:, 0] for c in np.array_split(U, 40)])
print(f"    sensitivity control: eps = 1.5 R/measured gives min eigenvalue {ev_bad.min():.4f} (expected < 0)")
ALL_OK &= ev_bad.min() < 0

# [7] global support-function inequality h(u) >= <grad h(w), u> for nearby pairs (all scales) --------
print("\n[7] global convexity / support check: h(u) - <grad h(w), u> >= 0 for pairs (u, w) at many scales")
dg = rng.integers(0, N, size=(3000, KTR))
base = cb.point_from_digits(dg)
worst = np.inf
for s_exp in range(0, KTR):
    d = lam**s_exp * (rng.random((3000, 2)) - 0.5)
    Uu = dirs_from_x(base + d)
    Ww = dirs_from_x(base + d + lam**s_exp * 0.3 * (rng.random((3000, 2)) - 0.5))
    # exact split: h(u) - <grad h(w),u> = R|u-w|^2/2 + eps [G(u) - <grad G(w),u>] for unit u, w
    # (computed this way to avoid cancelling two O(1) numbers)
    hu, _, _ = G_derivs(Uu, KTR, eps=1.0)
    _, gw, _ = G_derivs(Ww, KTR, eps=1.0)
    Gu = hu - R
    gGw = gw - R * Ww
    sc = np.sum((Uu - Ww) ** 2, axis=1)
    gap = R * sc / 2 + EPS * (Gu - np.sum(gGw * Uu, axis=1))
    keep = sc > 1e-24
    worst = min(worst, float(np.min(gap[keep] / sc[keep])))
print(f"    min over pairs of [h(u) - <grad h(w),u>]/|u-w|^2 = {worst:.4f} (>= 0 required; R/2 = {R/2} if eps = 0)")
ALL_OK &= worst > 0

# [8] double normals over Cantor directions ---------------------------------------------------
print(f"\n[8] double normals from the body at Cantor directions (depth {L}, all {N**L} corner points if feasible)")
Ldn = L
if N**Ldn <= 1_200_000:
    idx = np.arange(N**Ldn)
    dg = np.stack([(idx // N**(Ldn - 1 - k)) % N for k in range(Ldn)], axis=1)
else:
    dg = rng.integers(0, N, size=(1_000_000, Ldn))
e = cb.point_from_digits(dg)
f = cb.f_from_digits(dg)
U = dirs_from_x(e)
lengths = np.empty(len(U))
cross = np.empty(len(U))
supp_err = np.empty(len(U))
for sl in np.array_split(np.arange(len(U)), max(1, len(U) // 50000)):
    u = U[sl]
    hu, Xp, _ = G_derivs(u, KTR)       # contact point with outer normal u
    hm, Ym, _ = G_derivs(-u, KTR)      # contact point with outer normal -u
    D = Xp - Ym
    lengths[sl] = np.linalg.norm(D, axis=1)
    cross[sl] = np.linalg.norm(np.cross(D, u), axis=1) / lengths[sl]
    supp_err[sl] = np.maximum(np.abs(np.sum(Xp * u, axis=1) - hu), np.abs(np.sum(Ym * -u, axis=1) - hm))
pred = 2 * R + 2 * EPS * f
err = np.abs(lengths - pred)
print(f"    {len(U)} Cantor directions: max |(x-y) x u|/|x-y| = {cross.max():.2e};  max |<x,u>-h(u)| = {supp_err.max():.2e}")
print(f"    max | |x-y| - (2R + 2 eps f(e)) | = {err.max():.2e}  (eps*rho^L = {EPS*lam**(2*Ldn):.2e}, ulp(2R) = {np.spacing(2*R):.1e})")
ok = cross.max() < 1e-14 and err.max() < 1e-13
ALL_OK &= ok
print("    PASS" if ok else "    FAIL")

# generic Cantor points: KTR random digits (nonzero digits at every stage <= KTR), F truncated at KTR
dgg = rng.integers(1, N, size=(200000, KTR))
eg_ = cb.point_from_digits(dgg)
Ug = dirs_from_x(eg_)
_, Xq, _ = G_derivs(Ug, KTR)
_, Yq, _ = G_derivs(-Ug, KTR)
Dq = Xq - Yq
crq = np.linalg.norm(np.cross(Dq, Ug), axis=1) / np.linalg.norm(Dq, axis=1)
erq = np.abs(np.linalg.norm(Dq, axis=1) - (2 * R + 2 * EPS * cb.f_from_digits(dgg)))
print(f"    generic Cantor points (all {KTR} digits nonzero, 200000 pts): max cross = {crq.max():.2e}, max length error = {erq.max():.2e}")
ALL_OK &= crq.max() < 1e-14 and erq.max() < 1e-13

# control: directions over the middle of a transition zone (grad F != 0) are NOT double normals
ctl = []
for k in range(1, KTR + 1):
    dg = np.column_stack([rng.integers(0, N, size=(500, k - 1)), rng.integers(1, N, size=(500, 1))]) if k > 1 \
        else rng.integers(1, N, size=(500, 1))
    C = cb.point_from_digits(dg)
    gk = cb.gap(k)
    xg = C + np.array([-(R1 + R2) / 2 * gk, lam**k / 2])  # middle of the left transition strip of the child
    ug = dirs_from_x(xg)
    _, Xg, _ = G_derivs(ug, KTR)
    _, Yg, _ = G_derivs(-ug, KTR)
    ctl.append(np.linalg.norm(np.cross(Xg - Yg, ug), axis=1) / np.linalg.norm(Xg - Yg, axis=1))
ctl_min = [float(c.min()) for c in ctl]
print("    control (directions over mid-transition strips): min |(x-y) x u|/|x-y| per stage k = 1.."
      f"{KTR}: " + ", ".join(f"{c:.1e}" for c in ctl_min))
print("    (nonzero at every stage: not double normals; the size decays like eps*lam^(k+1); stages 1-6 must exceed 1e-13)")
ALL_OK &= min(ctl_min[:6]) > 1e-13 and min(ctl_min) > 0

# brute force: contact point from a dense cloud of boundary points near the Cantor direction
print("    brute-force support point: for 50 Cantor directions, argmax <z,u> over 40401 boundary points grad h(w)")
bf = 0.0
for j in range(50):
    x0 = e[j * (len(e) // 50)]
    k0 = 3
    tx = np.linspace(-1, 1, 201) * lam**k0
    X, Y = np.meshgrid(tx, tx)
    Wd = dirs_from_x(x0 + np.column_stack([X.ravel(), Y.ravel()]))
    _, Z, _ = G_derivs(Wd, KTR)
    u = dirs_from_x(x0[None])[0]
    jbest = np.argmax(Z @ u)
    bf = max(bf, float(np.linalg.norm(Z[jbest] - G_derivs(u[None], KTR)[1][0])))
print(f"    max distance brute-force maximiser vs grad h(u) = {bf:.2e}")
ALL_OK &= bf < 1e-12

# width critical: w(u') - w(u) = O(|u'-u|^2) at Cantor directions (finite differences on the sphere)
print(f"    width along geodesics from generic Cantor directions: max |w(u_d)-w(u)|/d^2, d = 1e-2..1e-8")
uu = Ug[:4000]
qmax = 0.0
for dd in 10.0 ** -np.arange(2, 9):
    a = rng.normal(size=uu.shape); a -= np.sum(a * uu, axis=1)[:, None] * uu; a /= np.linalg.norm(a, axis=1)[:, None]
    ud = np.cos(dd) * uu + np.sin(dd) * a
    # w = 2R + 2 eps G on unit vectors; difference computed from the G-part to avoid cancellation
    w0 = 2 * EPS * (G_derivs(uu, KTR, eps=1.0)[0] - R)
    wd = 2 * EPS * (G_derivs(ud, KTR, eps=1.0)[0] - R)
    q = np.abs(wd - w0) / dd**2
    qmax = max(qmax, float(np.max(q)))
    print(f"      d={dd:.0e}: max |w(u_d)-w(u)|/d^2 = {np.max(q):.4e}")
print(f"    Taylor bound eps (BG + sup F) = {EPS * (BG + b['fmax']):.4e}")
ALL_OK &= qmax <= EPS * (BG + b["fmax"])

# [9] box dimension of the computed length set ---------------------------------------------------
print(f"\n[9] box-counting dimension of the computed lengths (2R + 2 eps f) at depth L={Ldn}")
fh = (lengths - 2 * R) / (2 * EPS)  # normalised from the body-computed lengths
rho = lam**2
T = (N - 1) * rho / (1 - rho)
target = np.log(M) / np.log(1 / lam)
print(f"    target log M/log(1/lam) = {target:.6f};  normalisation error max|fhat - f| = {np.max(np.abs(fh - f)):.2e}")
print("      delta        N(delta)   log N/log(1/delta)   local slope")
prevN = prevd = None
slopes = []
for j2 in range(2, 2 * Ldn + 1):
    delta = T * rho ** (j2 / 2)
    cnt = len(np.unique(np.floor(fh / delta)))
    line = f"    {delta:10.3e}  {cnt:10d}   {np.log(cnt)/np.log(1/delta):.6f}"
    if prevN is not None:
        sl = np.log(cnt / prevN) / np.log(prevd / delta)
        slopes.append(sl)
        line += f"            {sl:.6f}"
    print(line)
    prevN, prevd = cnt, delta
slopes = np.array(slopes)
js = np.arange(2, 2 * Ldn - 1)  # exclude the finest scale delta = T rho^L, where the finite set saturates
cnts = np.array([len(np.unique(np.floor(fh / (T * rho ** (j / 2))))) for j in js])
fit = np.polyfit(np.log(1 / (T * rho ** (js / 2))), np.log(cnts), 1)[0]
full = [np.log(cnts[i + 2] / cnts[i]) / np.log(1 / rho) for i in range(len(js) - 2)]
print(f"    least-squares slope, delta from T rho to T rho^({Ldn}-1/2) = {fit:.6f}; target {target:.6f}")
print(f"    slopes over full periods (delta -> delta*rho): " + ", ".join(f"{x:.4f}" for x in full))
ALL_OK &= abs(fit - target) < 0.03 and fit > 0.75 and max(abs(np.array(full) - target)) < 0.03

print("\nALL CHECKS PASS" if ALL_OK else "\nSOME CHECK FAILED")
sys.exit(0 if ALL_OK else 1)
