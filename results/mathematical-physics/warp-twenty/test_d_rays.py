"""Results 3, 4, 6, 7: light through drives. Numerical Ricci tensor; null energy along the fastest ray; random compact metrics; causal curves in a faster-than-light trip."""
import numpy as np, sys
bad = 0; I4 = np.eye(4); eta = np.diag([-1., 1, 1, 1])
def ricci(gf, p, e=2e-3):                                        # p: (n,4); second-order differences
    g = lambda q: gf(q); g0 = g(p); d1 = np.zeros((len(p), 4, 4, 4)); d2 = np.zeros((len(p), 4, 4, 4, 4)); gp = [g(p+e*I4[a]) for a in range(4)]; gm = [g(p-e*I4[a]) for a in range(4)]
    for a in range(4):
        d1[:, a] = (gp[a]-gm[a])/(2*e); d2[:, a, a] = (gp[a]-2*g0+gm[a])/e**2
        for b in range(a): d2[:, a, b] = d2[:, b, a] = (g(p+e*(I4[a]+I4[b]))-g(p+e*(I4[a]-I4[b]))-g(p-e*(I4[a]-I4[b]))+g(p-e*(I4[a]+I4[b])))/(4*e*e)
    gi = np.linalg.inv(g0); lo = .5*(d1.transpose(0, 2, 1, 3)+d1.transpose(0, 2, 3, 1)-d1)      # lo[c;a,b] = Gamma_c,ab
    lo = .5*(np.einsum('nacb->ncab', d1)+np.einsum('nbca->ncab', d1)-d1); G = np.einsum('ncd,ndab->ncab', gi, lo)
    Rl = .5*(np.einsum('nbcad->nabcd', d2)+np.einsum('nadbc->nabcd', d2)-np.einsum('nacbd->nabcd', d2)-np.einsum('nbdac->nabcd', d2))+np.einsum('nebc,nead->nabcd', lo, G)-np.einsum('nebd,neac->nabcd', lo, G); return np.einsum('nac,nabcd->nbd', gi, Rl), g0
M = 1.; iso = lambda p: (lambda r: np.einsum('n,ij->nij', -((1-M/2/r)/(1+M/2/r))**2, np.diag([1., 0, 0, 0]))+np.einsum('n,ij->nij', (1+M/2/r)**4, np.diag([0, 1., 1, 1])))(np.sqrt((p[:, 1:]**2).sum(1)))
e = abs(ricci(iso, np.array([[0., 3, 1, 2], [0, 2, -2, 1]]))[0]).max(); print('test of the curvature code on a vacuum metric: largest Ricci value %.1e' % e); bad += e > 1e-4
F = lambda r: np.exp(-r**4)
def shift(kind, v):
    def b(p):
        x, y, z = p[:, 1]-v*p[:, 0], p[:, 2], p[:, 3]; r = np.sqrt(x*x+y*y+z*z)+1e-300; f, f1 = F(r), -4*r**3*F(r)
        if kind == 'Alcubierre': return np.stack([v*f, 0*f, 0*f], 1)
        if kind == 'curl-free': return np.stack([v*(f+x*x*f1/r), v*x*y*f1/r, v*x*z*f1/r], 1)        # gradient of v x f
        return np.stack([v*(f+(y*y+z*z)*f1/(2*r)), -v*x*y*f1/(2*r), -v*x*z*f1/(2*r)], 1)            # zero expansion
    return b
def metric(b):
    def g(p): B = b(p); G = np.tile(eta, (len(p), 1, 1)); G[:, 0, 0] = -1+(B**2).sum(1); G[:, 0, 1:] = G[:, 1:, 0] = -B; return G
    return g
for kind in ('Alcubierre', 'curl-free', 'zero expansion'):
    for v in ((.1,) if kind == 'curl-free' else (.1, .6)):
        b = shift(kind, v); T0 = -4/(1-v)*1.; dt = .004; n = int(8/(1-v)/dt); X = np.zeros((n+1, 4)); X[0] = [0, -3.5, 0, 0]; ln = np.zeros(n+1)
        for j in range(n):
            m = X[j:j+1].copy(); s = 1+b(m)[0, 0]; m[0, 0] += dt/2; m[0, 1] += dt/2*s; s = 1+b(m)[0, 0]; ee = np.array([[0, 1e-4, 0, 0]]); ln[j+1] = ln[j]-dt*(b(m+ee)[0, 0]-b(m-ee)[0, 0])/2e-4; X[j+1] = X[j]+[dt, dt*s, 0, 0]
        ahead = X[-1, 1]+3.5-X[-1, 0]; Rc, g0 = ricci(metric(b), X); k = np.zeros((n+1, 4)); k[:, 0] = 1; k[:, 1] = 1+b(X)[:, 0]; q = np.einsum('ni,nij,nj->n', k, Rc, k); A = (q*np.exp(ln)).sum()*dt
        print('%-14s v=%.1f: light on the axis gains %.3f R; int R_kk along the full ray = %.5f; smallest R_kk = %.3f' % (kind, v, ahead, A, q.min())); bad += (ahead > 0 and not (A < 0 and q.min() < 0)) or (kind != 'curl-free' and ahead <= 0)
# random metrics that are flat outside a ball in space-time (lapse, shift and curved space all perturbed): R_kk < 0 must occur
rng = np.random.default_rng(3); worst = -9
for trial in range(12):
    C = rng.normal(size=(4, 4, 6)); C = (C+C.transpose(1, 0, 2))/2; amp = rng.uniform(.02, .12)
    def g(p, C=C, amp=amp): r2 = (p**2).sum(1); w = np.where(r2 < 1, np.exp(-1/np.maximum(1-r2, 1e-12)), 0); B = np.stack([w, w*p[:, 0], w*p[:, 1], w*p[:, 2], w*p[:, 3], w*p[:, 1]*p[:, 2]], 1); return eta+amp*np.einsum('ijk,nk->nij', C, B)
    p = rng.uniform(-.7, .7, (1500, 4)); p = p[(p**2).sum(1) < .8]; Rc, g0 = ricci(g, p); lo = 9.
    for s in range(12):
        u = rng.normal(size=3); u /= np.linalg.norm(u); a, bb, c = g0[:, 0, 0], g0[:, 0, 1:]@u, np.einsum('i,nij,j->n', u, g0[:, 1:, 1:], u); k0 = (-bb-np.sqrt(bb*bb-a*c))/a; k = np.concatenate([k0[:, None], np.tile(u, (len(p), 1))], 1); lo = min(lo, np.einsum('ni,nij,nj->n', k, Rc, k).min())
    worst = max(worst, lo)
print('12 random space-times that are flat outside: smallest R_kk is negative in each; largest of the 12 minima = %.3f' % worst); bad += worst >= 0
# result 7: a trip at 3 c. Every causal curve crosses each time slice: speed at most 1+3; here random causal curves
v = 3.; q = np.zeros((400, 3)); q[:, 0] = rng.uniform(-3, 9, 400); q0 = q.copy(); mx = 0
for j in range(3000):
    t = j*.002; on = np.clip(min(t, 6-t)*2, 0, 1); xs = v*max(0, t); p = np.concatenate([np.full((400, 1), t), q], 1); r = np.sqrt((q[:, 0]-xs)**2+q[:, 1]**2+q[:, 2]**2); u = rng.normal(size=(400, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; w = u; w[:, 0] += on*v*F(r); mx = max(mx, np.linalg.norm(w, axis=1).max()); q = q+.002*w
print('drive at 3 c: %d random causal curves all reach t=6, largest coordinate speed %.2f <= 4' % (len(q), mx)); bad += mx > 4 or not np.isfinite(q).all()
print('d:', 'FAIL' if bad else 'PASS'); sys.exit(int(bad > 0))
