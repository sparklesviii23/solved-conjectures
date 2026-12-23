"""Certificate 4: Monte Carlo stars. Draw both populations, move one third of the stars along their orbits in their own halo, compare the (R,v) histograms
with each other and with the exact density. Uses only the potentials and the distribution functions."""
import numpy as np, sys
from twin import *
c = 2.; n = int(1.2e6); F = Table(c); rng = np.random.default_rng(11); bad = 0
def rep(ok, t): global bad; bad += not ok; print('PASS' if ok else 'FAIL', t)
def ball(m): y = rng.normal(size=(m, 3)); return y/np.linalg.norm(y, axis=1)[:, None]*rng.random((m, 1))**(1/3)
def draw(model):
    X, V = [], []; got = 0; top = 2.05
    while got < n:
        x, v = ball(400000), ball(400000); r2, v2 = (x*x).sum(1), (v*v).sum(1)
        if model == 2: k = (1+c*r2)*(1+c*v2) < 1+c
        else: L = np.linalg.norm(np.cross(x, v), axis=1); E2 = r2+v2; k = np.flatnonzero(E2+c*L*L < 1); h = F(E2[k], L[k]); assert h.max() < top; k = k[rng.random(k.size)*top < h]
        X.append(x[k]); V.append(v[k]); got += len(X[-1])
    return np.concatenate(X)[:n], np.concatenate(V)[:n]
acc = {1: lambda x: -x, 2: lambda x: -(1+c)*x/(1+c*(x*x).sum(1))[:, None]**2}
def move(x, v, a, steps=300, dt=.02):
    x, v = x.copy(), v.copy(); g = a(x)
    for _ in range(steps): v += dt/2*g; x += dt*v; g = a(x); v += dt/2*g
    return x, v
nb = 24; eR = np.linspace(0, 1, nb+1)
hist = lambda x, v: np.histogram2d(np.hypot(x[:, 0], x[:, 1]), abs(v[:, 2]), bins=[eR, eR])[0]
g, wg = leggauss(6); ce = lambda i: (eR[i]+eR[i+1])/2+g*(eR[1]/2); ex = np.zeros((nb, nb))
sub = 8
for i in range(nb):
    for j in range(nb):
        rr = (np.arange(sub)+.5)/sub/nb+eR[i]; vv = (np.arange(sub)+.5)/sub/nb+eR[j]; RR, VV = np.meshgrid(rr, vv, indexing='ij'); ex[i, j] = np.where(W2(RR**2, c) > VV**2, P2(RR, VV, c)*RR, 0).sum()
ex *= n/ex.sum(); H = {}; mom = {}
for m in (1, 2):
    x, v = draw(m); y, u = move(x[:n//3], v[:n//3], acc[m]); H[m] = hist(x, v); Hm = hist(y, u)*3; mom[m] = [(np.hypot(x[:, 0], x[:, 1])**(2*i)*v[:, 2]**(2*j)).mean() for i, j in ((0, 1), (1, 1), (0, 2), (1, 2), (0, 3))]
    k = ex > 50; z = ((Hm[k]/3-ex[k]/3)**2/(ex[k]/3)).sum()/k.sum(); z0 = ((H[m][k]-ex[k])**2/ex[k]).sum()/k.sum(); rep(z < 1.25 and z0 < 1.25, 'halo %d: chi^2 per bin against the exact P: %.3f at the start, %.3f after 6 time units of orbit integration (%d bins)' % (m, z0, z, k.sum()))
k = H[1]+H[2] > 50; z = ((H[1][k]-H[2][k])**2/(H[1][k]+H[2][k])).sum()/k.sum(); rep(z < 1.2, 'halo 1 against halo 2, %d stars each: chi^2 per bin %.3f (%d bins)' % (n, z, k.sum()))
d = max(abs(a/b-1) for a, b in zip(mom[1], mom[2])); rep(d < 6e-3, 'moments <v^2>, <R^2v^2>, <v^4>, <R^2v^4>, <v^6>: largest relative difference %.1e' % d)
sys.exit(bad > 0)
