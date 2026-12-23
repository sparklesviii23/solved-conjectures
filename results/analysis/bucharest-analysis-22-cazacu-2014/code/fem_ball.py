"""Axisymmetric P1 FEM for mu*(B_R; a), N=3, n=3, collinear poles on the z-axis.
NUMERICS ONLY (Rayleigh-Ritz upper bounds up to quadrature error).
Two formulations:
  (u)  min int|grad u|^2 / int V u^2                    (direct)
  (w)  u = phi*w, phi = prod|x-a_i|^{-(N-2)/n}:
       mu* = mu0 + min int phi^2|grad w|^2 / int V phi^2 w^2   (ground-state transform, identity (3.2))
Usage: python -I fem_ball.py R [level] [poles_z comma list]
"""
import sys, numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.spatial import Delaunay

N, n = 3, 3
mu0 = (N-2)**2/n**2
muw = (N-2)**2/(4*n-4)

def V(rho, z, P):
    # V = sum_{i<j} |a_i-a_j|^2 /(|x-a_i|^2 |x-a_j|^2), poles (0,0,P[i])
    d2 = [rho**2 + (z-p)**2 for p in P]
    s = 0.0
    for i in range(len(P)):
        for j in range(i+1, len(P)):
            s = s + (P[i]-P[j])**2/(d2[i]*d2[j])
    return s

def phi(rho, z, P):
    s = 1.0
    for p in P:
        s = s*(rho**2+(z-p)**2)**(-(N-2)/(2*n))
    return s

def mesh(R, P, level, rmin=1e-6):
    hmax = 0.08/level
    pts = []
    # background grid
    Rin = min(R, 3.0)
    xs = np.arange(0, Rin+1e-12, hmax)
    for x in xs:
        for zz in np.arange(-Rin, Rin+1e-12, hmax):
            if x*x+zz*zz < (Rin-0.5*hmax)**2 and min((x)**2+(zz-p)**2 for p in P) > (0.3)**2:
                pts.append((x, zz))
    # graded polar layers for 3 < r < R (spacing ~ hmax*r/3)
    r = Rin
    while r < R - 1e-9:
        hr = hmax*r/3.0
        r = r + hr
        if r >= R - 0.3*hr: break
        m = int(np.ceil(np.pi*r/hr))
        for k in range(m+1):
            t = np.pi*k/m
            pts.append((r*np.sin(t), r*np.cos(t)))
    # rings around poles (geometric)
    q = 1.0+0.25/level
    for p in P:
        pts.append((0.0, p))
        r = rmin
        while r < 0.32:
            m = max(6, int(np.ceil(np.pi*r/(r*(q-1)))))
            for k in range(m+1):
                t = np.pi*k/m
                x, zz = r*np.sin(t), p + r*np.cos(t)
                if x*x+zz*zz < (R-0.3*hmax)**2:
                    pts.append((abs(x), zz))
            r *= q
    # boundary arc and axis
    m = int(np.ceil(np.pi*R/(0.5*hmax*max(1.0, R/3.0))))
    for k in range(m+1):
        t = np.pi*k/m
        pts.append((R*np.sin(t), R*np.cos(t)))
    pts = np.array(pts)
    pts[:, 0] = np.where(pts[:, 0] < 1e-14, 0.0, pts[:, 0])
    # dedupe with relative tolerance (keep tiny rings near poles)
    key = np.round(pts*1e12)  # coarse key only for points away from poles
    near = np.array([min((x*x+(zz-p)**2) for p in P) < 1e-6 for x, zz in pts])
    far_u = np.unique(np.round(pts[~near], 12), axis=0)
    pts = np.vstack([far_u, np.unique(pts[near], axis=0)])
    tri = Delaunay(pts)
    T = tri.simplices
    # remove degenerate
    a, b, c = pts[T[:, 0]], pts[T[:, 1]], pts[T[:, 2]]
    area = 0.5*np.abs((b[:, 0]-a[:, 0])*(c[:, 1]-a[:, 1])-(c[:, 0]-a[:, 0])*(b[:, 1]-a[:, 1]))
    T = T[area > 1e-18]
    bnd = np.where(np.abs(np.hypot(pts[:, 0], pts[:, 1]) - R) < 1e-9)[0]
    return pts, T, bnd

# Dunavant degree-5, 7 points (interior)
QB = np.array([[1/3,1/3],[0.0597158717,0.4701420641],[0.4701420641,0.0597158717],[0.4701420641,0.4701420641],
               [0.7974269853,0.1012865073],[0.1012865073,0.7974269853],[0.1012865073,0.1012865073]])
QW = np.array([0.225,0.1323941527,0.1323941527,0.1323941527,0.1259391805,0.1259391805,0.1259391805])

def assemble(pts, T, wK, wM):
    a, b, c = pts[T[:, 0]], pts[T[:, 1]], pts[T[:, 2]]
    J = np.stack([b-a, c-a], axis=2)  # (nt,2,2)
    det = J[:, 0, 0]*J[:, 1, 1]-J[:, 0, 1]*J[:, 1, 0]
    area = 0.5*np.abs(det)
    Jinv = np.linalg.inv(J)
    G = np.array([[-1, -1], [1, 0], [0, 1]], float)  # ref grads
    grads = np.einsum('kj,tji->tki', G, Jinv)  # (nt,3,2)
    Kw = np.zeros(len(T)); Ml = np.zeros((len(T), 3, 3))
    for (l1, l2), qw in zip(QB, QW):
        xq = a + l1*(b-a) + l2*(c-a)
        Kw += qw*wK(xq[:, 0], xq[:, 1])
        Lm = np.array([1-l1-l2, l1, l2])
        Ml += qw*wM(xq[:, 0], xq[:, 1])[:, None, None]*np.outer(Lm, Lm)[None]
    Ke = np.einsum('tki,tli->tkl', grads, grads)*(Kw*area)[:, None, None]
    Me = Ml*area[:, None, None]
    I = np.repeat(T, 3, axis=1).ravel(); Jj = np.tile(T, (1, 3)).ravel()
    K = sp.coo_matrix((Ke.ravel(), (I, Jj)), shape=(len(pts),)*2).tocsr()
    M = sp.coo_matrix((Me.ravel(), (I, Jj)), shape=(len(pts),)*2).tocsr()
    return K, M

def solve(R, P, level, form, rmin=1e-6):
    pts, T, bnd = mesh(R, P, level, rmin)
    if form == 'w':
        wK = lambda r, z: phi(r, z, P)**2*r
        wM = lambda r, z: V(r, z, P)*phi(r, z, P)**2*r
    else:
        wK = lambda r, z: r
        wM = lambda r, z: V(r, z, P)*r
    K, M = assemble(pts, T, wK, wM)
    used = np.unique(T.ravel())
    free = np.setdiff1d(used, bnd)
    K = K[free][:, free]; M = M[free][:, free]
    if form == 'E':
        # bottom of spectrum of -Lap - muw V at mu=muw, in L^2: (K - (muw-mu0) MV) w = E M0 w, u=phi w
        wK = lambda r, z: phi(r, z, P)**2*r
        wM = lambda r, z: V(r, z, P)*phi(r, z, P)**2*r
        w0 = lambda r, z: phi(r, z, P)**2*r
        K, MV = assemble(pts, T, wK, wM)
        _, M0 = assemble(pts, T, wK, w0)
        A = (K - (muw-mu0)*MV)[free][:, free]; B = M0[free][:, free]
        return sla.eigsh(A, k=1, M=B, sigma=-50.0, which='LM')[0][0], len(pts)
    val = sla.eigsh(K, k=1, M=M, sigma=0, which='LM')[0][0]
    mu = mu0+val if form == 'w' else val
    return mu, len(pts)

if __name__ == '__main__':
    R = float(sys.argv[1]); level = float(sys.argv[2]) if len(sys.argv) > 2 else 1
    P = [float(s) for s in sys.argv[3].split(',')] if len(sys.argv) > 3 else [-1.0, 0.0, 1.0]
    rmin = float(sys.argv[4]) if len(sys.argv) > 4 else 1e-6
    forms = sys.argv[5].split(',') if len(sys.argv) > 5 else ['w', 'u']
    for form in forms:
        mu, nn = solve(R, P, level, form, rmin)
        if form == 'E':
            print(f"R={R} level={level} rmin={rmin} form=E nodes={nn} E_h(muw)={mu:.6e}"); continue
        print(f"R={R} level={level} form={form} nodes={nn} mu_h={mu:.6f}  (mu0={mu0:.6f}, muw={muw:.6f})")
