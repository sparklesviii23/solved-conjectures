"""Linear water waves over an axisymmetric seabed that is flat in rings, exact linear theory (mode matching).
rings = [(r1, h1), (r2, h2), ...]: depth h1 for r < r1, h2 for r1 < r < r2, ...; depth h outside the last radius. cyl = a > 0: a vertical cylinder of radius a from surface to bed.
Angular mode n, real standing-wave form: outside u0 = J_n(k0 r) - tan(delta) Y_n(k0 r), S_n = exp(2 i delta_n). delta = 0 mod pi: exactly transparent to J_n(k0 r) exp(i n theta)."""
import numpy as np
from scipy.special import jv, yv, ive, kve, jvp, yvp
from scipy.optimize import brentq
def roots(K, h, M):
    """k0 (cosh mode) and k_1..k_M (cos modes)"""
    k0 = brentq(lambda k: k*np.tanh(k*h)-K, 1e-12, max(K, 1/h)*10+10, xtol=1e-15, rtol=1e-15); out = [k0]
    for m in range(1, M+1): out.append(brentq(lambda q: q*np.sin(q)+K*h*np.cos(q), (m-.5)*np.pi, m*np.pi, xtol=1e-14, rtol=1e-15)/h)
    return np.array(out)
def norm(k, h, M):
    """integral of f_m^2 over the depth; f_0 = cosh k0(z+h)/cosh k0h, f_m = cos k_m(z+h)"""
    N = h/2+np.sin(2*k*h)/(4*k); N[0] = (h/2+np.sinh(2*k[0]*h)/(4*k[0]))/np.cosh(k[0]*h)**2; return N
def cross(k, h, q, d):
    """G[m, l] = int_{-d}^0 f_m(z; k, h) g_l(z; q, d) dz, d <= h. Both satisfy f' = K f at z = 0 and g' = 0 at z = -d: (q^2-k^2) int f g = -f'(-d) g(-d)   (signs: f'' = -k^2 f; mode 0 has k^2 -> -k0^2)"""
    k2, q2 = k**2, q**2; k2, q2 = k2.copy(), q2.copy(); k2[0] *= -1; q2[0] *= -1
    fp = -k*np.sin(k*(h-d)); fp[0] = k[0]*np.sinh(k[0]*(h-d))/np.cosh(k[0]*h); g = np.ones_like(q); g[0] = 1/np.cosh(q[0]*d)
    D = q2[None, :]-k2[:, None]
    with np.errstate(divide='ignore', invalid='ignore'): G = -fp[:, None]*g[None, :]/D
    return G
def rad(kind, n, k, r, ref):
    """radial functions and derivatives, evanescent ones scaled to 1 at r = ref"""
    v = np.empty(len(k)); dv = np.empty(len(k)); x = k*r
    if kind == 'reg':
        v[0], dv[0] = jv(n, x[0]), k[0]*jvp(n, x[0]); y, y0 = x[1:], k[1:]*ref; s = np.exp(y-y0)/ive(n, y0); v[1:] = ive(n, y)*s; dv[1:] = k[1:]*(ive(n+1, y)+n/y*ive(n, y))*s
    else:
        v[0], dv[0] = yv(n, x[0]), k[0]*yvp(n, x[0]); y, y0 = x[1:], k[1:]*ref; s = np.exp(y0-y)/kve(n, y0); v[1:] = kve(n, y)*s; dv[1:] = k[1:]*(-kve(n+1, y)+n/y*kve(n, y))*s
    return v, dv
def solve(rings, h, K, n, M=30, cyl=0, full=False):
    """tan(delta_n)"""
    R = [r for r, _ in rings]; H = [d for _, d in rings]+[h]; J = len(R); Q = M+1; ks = [roots(K, d, M) for d in H]; Ns = [norm(k, d, M) for k, d in zip(ks, H)]
    # unknowns: region j < J: A_j (reg), B_j (sing); region J: evanescent sing + tan(delta) of Y_n. Region 0 without cylinder: B_0 = 0
    off = [2*Q*j for j in range(J)]; nun = 2*Q*J+Q; A = np.zeros((nun, nun)); b = np.zeros(nun); row = 0
    inn = lambda j: (R[j-1] if j else (cyl or R[0]*.5)); out = lambda j: R[j]
    if cyl:
        v, dv = rad('reg', n, ks[0], cyl, out(0)); w, dw = rad('sing', n, ks[0], cyl, inn(0)); A[range(Q), range(Q)] = dv; A[range(Q), range(Q, 2*Q)] = dw
    else: A[range(Q), range(Q, 2*Q)] = 1
    row = Q
    for j in range(J):
        r = R[j]; dl, dr = H[j], H[j+1]
        vl, dvl = rad('reg', n, ks[j], r, out(j)); wl, dwl = rad('sing', n, ks[j], r, inn(j))
        if j+1 < J: vr, dvr = rad('reg', n, ks[j+1], r, out(j+1)); wr, dwr = rad('sing', n, ks[j+1], r, inn(j+1))
        else: vr, dvr = rad('reg', n, ks[J], r, r); wr, dwr = rad('sing', n, ks[J], r, r); vr0, dvr0 = vr[0], dvr[0]
        cl, cr = off[j], (off[j+1] if j+1 < J else 2*Q*J)
        def L(mat, col, vals): return mat*vals[None, :]
        if dl <= dr: G = cross(ks[j+1], dr, ks[j], dl) if dl < dr else np.diag(Ns[j]); PL, PR = np.diag(Ns[j]), G.T; FL, FR = G, np.diag(Ns[j+1])   # value on shallow (left) modes; flux on deep (right) modes
        else: G = cross(ks[j], dl, ks[j+1], dr); PL, PR = G.T, np.diag(Ns[j+1]); FL, FR = np.diag(Ns[j]), G
        for (ml, mr, dv) in ((PL, PR, 0), (FL, FR, 1)):
            a1, a2, b1, b2 = (dvl, dwl, dvr, dwr) if dv else (vl, wl, vr, wr)
            A[row:row+Q, cl:cl+Q] = ml*a1; A[row:row+Q, cl+Q:cl+2*Q] = ml*a2
            if j+1 < J: A[row:row+Q, cr:cr+Q] = -mr*b1; A[row:row+Q, cr+Q:cr+2*Q] = -mr*b2
            else: A[row:row+Q, cr:cr+Q] = -mr*b2; b[row:row+Q] = mr[:, 0]*b1[0]
            row += Q
    sc = abs(A).max(0); sc[sc == 0] = 1; x = np.linalg.solve(A/sc, b)/sc; t = -x[2*Q*J]
    return (t, x, ks, Ns, H, R) if full else t
def phase(rings, h, K, n, **kw): return np.arctan(solve(rings, h, K, n, **kw))
if __name__ == '__main__':
    # flat bed: no scattering; energy check is built in (tan delta is real). Convergence for a shoal
    print('flat', solve([(1., 1.)], 1., 1.3, 2)); 
    for M in (10, 20, 40, 80): print(M, [round(float(solve([(1., .3)], 1., 1.3, n, M=M)), 7) for n in range(5)], [round(float(solve([(1.5, .6), (2.2, 1.4)], 1., 1.3, n, M=M, cyl=1.)), 7) for n in range(4)])
