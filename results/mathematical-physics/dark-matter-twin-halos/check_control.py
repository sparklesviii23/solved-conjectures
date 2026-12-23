"""Control: data that do separate the two haloes. Proper motions (both sky components of the velocity) against line-of-sight data only.
Bhattacharyya bound: the best test between the two models with N stars has error probability <= BC^N / 2."""
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
from twin import *
def draw2(c, n, rng):
    X, V, m = [], [], 0; b = lambda k: (lambda y: y/np.linalg.norm(y, axis=1)[:, None]*rng.random((k, 1))**(1/3))(rng.normal(size=(k, 3)))
    while m < n: x, v = b(4*n), b(4*n); k = (1+c*(x*x).sum(1))*(1+c*(v*v).sum(1)) < 1+c; X.append(x[k]); V.append(v[k]); m += k.sum()
    return np.concatenate(X)[:n], np.concatenate(V)[:n]
def q12(R, vx, vy, v, c, F, m=16):
    """Densities of (R, vR=vx, vT=vy, vlos=v): integral over z of f1 and of f2."""
    s2 = vx*vx+vy*vy+v*v; q2 = 2*np.sqrt(np.maximum(W2(s2, c)-R*R, 0)); a = 1+c*(vx*vx+vy*vy); b = c*R*v*vx; K = 1-R*R-s2-c*R*R*(v*v+vy*vy); D = b*b+a*K; g, w = leggauss(m); h = np.sqrt(np.maximum(D, 0))/a; z = (b/a)[:, None]+h[:, None]*g
    L = np.sqrt((z*vy[:, None])**2+(z*vx[:, None]-(R*v)[:, None])**2+((R*vy)**2)[:, None]); E2 = (R*R+s2)[:, None]+z*z; return h*(F(E2, L)@w), q2
def qpm(R, vx, vy, c, F, m=20):
    """The same with the line-of-sight velocity integrated out: data (R, vR, vT)."""
    g, w = leggauss(m); th = np.pi/2*g; a = 1+c*(vx*vx+vy*vy); m1 = np.sqrt(np.maximum(a*(1-R*R-vx*vx-vy*vy*(1+c*R*R))/(a*(1+c*R*R)-(c*R*vx)**2), 0)); m2 = np.sqrt(np.maximum(W2(R*R, c)-vx*vx-vy*vy, 0)); o1 = o2 = 0
    for t, ww in zip(th, w): v = np.sin(t); o1 = o1+ww*np.cos(t)*m1*q12(R, vx, vy, m1*v, c, F)[0]; o2 = o2+ww*np.cos(t)*m2*q12(R, vx, vy, m2*v, c, F)[1]
    return o1, o2
bad = 0
for c in (1., 2., 2.8):
    rng = np.random.default_rng(3); F = Table(c, 40 if c > 2.2 else 28); n = 60000; x, v = draw2(c, n, rng); R = np.hypot(x[:, 0], x[:, 1]); er = x[:, :2]/R[:, None]; vR = (v[:, :2]*er).sum(1); vT = v[:, 1]*er[:, 0]-v[:, 0]*er[:, 1]
    q1, q2 = q12(R, vR, vT, v[:, 2], c, F); r = np.sqrt(q1/q2); BC = r.mean(); er_ = r.std()/n**.5; N = np.log(1/(2*.00135))/-np.log(BC); m = 15000; p1, p2 = qpm(R[:m], vR[:m], vT[:m], c, F); rp = np.sqrt(p1/p2); BP = rp.mean(); NP = np.log(1/(2*.00135))/-np.log(BP); bad += not BP+4*rp.std()/m**.5 < 1; w = q1/q2; mass = w.mean()
    # dispersions along the two sky directions, model 1 by reweighting (its support outside model 2 is missed; use direct draw instead)
    y, u = [], []; 
    while sum(map(len, y)) < 200000:
        a = rng.normal(size=(400000, 6)); p = a[:, :3]/np.linalg.norm(a[:, :3], axis=1)[:, None]*rng.random((400000, 1))**(1/3); o = a[:, 3:]/np.linalg.norm(a[:, 3:], axis=1)[:, None]*rng.random((400000, 1))**(1/3); L = np.linalg.norm(np.cross(p, o), axis=1); E2 = (p*p).sum(1)+(o*o).sum(1); k = np.flatnonzero(E2+c*L*L < 1); h = F(E2[k], L[k]); k = k[rng.random(k.size)*h.max() < h]; y.append(p[k]); u.append(o[k])
    y, u = np.concatenate(y), np.concatenate(u); X2, V2 = draw2(c, 200000, rng); out = []
    for a, b in ((y, u), (X2, V2)):
        r3 = np.linalg.norm(a, axis=1); vr = (a*b).sum(1)/r3; vt2 = ((b*b).sum(1)-vr**2)/2; Rr = np.hypot(a[:, 0], a[:, 1]); e = a[:, :2]/Rr[:, None]; s = (Rr > .4) & (Rr < .6); pr = ((b[:, :2]*e).sum(1)[s]**2).mean(); pt = ((b[:, 1]*e[:, 0]-b[:, 0]*e[:, 1])[s]**2).mean(); t = (r3 > .45) & (r3 < .55); out.append((np.median(Rr), np.median(r3), (b[:, 2]**2).mean(), pt/pr, 1-vt2[t].mean()/(vr[t]**2).mean()))
    slope = lambda r: -2*c*r*r/(3-c*r*r)-6*c*r*r/(1+c*r*r); rh = out[1][1]; M = lambda r: (1+c)/(1+c*r*r)**2
    ok = abs(out[0][2]/out[1][2]-1) < .02 and BC+4*er_ < 1; bad += not ok
    print('%s c=%.1f  BC = %.5f +- %.5f, so %d stars with exact R and all three velocity components give a mean error probability < 0.00135 (equal priors); without the line-of-sight component BC = %.4f +- %.4f, %d stars; line of sight only: BC = 1, no number of stars is enough' % ('PASS' if ok else 'FAIL', c, BC, er_, np.ceil(N), BP, rp.std()/m**.5, np.ceil(NP)))
    print('     half-number radius: projected %.3f, 3D %.3f; <v_los^2> = %.4f and %.4f; anisotropy beta at r=0.5: halo 1 %.3f, halo 2 %.3f; tangential/radial proper-motion variance at R=0.4-0.6: %.3f and %.3f' % (out[1][0], rh, out[0][2], out[1][2], out[0][4], out[1][4], out[0][3], out[1][3]))
    print('     density slope at the 3D half-number radius: halo 1 0, halo 2 %.2f; density ratio 2/1 at r=0: %.2f, at half-number radius %.2f; enclosed mass ratio at half-number radius %.3f, equal masses at r = %.3f; share of model-1 stars outside the region of model 2: %.4f' % (slope(rh), 1+c, (1+c)*(1-c*rh*rh/3)/(1+c*rh*rh)**3, M(rh), np.sqrt(Lmax(c)), 1-mass))
sys.exit(bad > 0)
