"""Survey of k(alpha) on [theta1, theta2].  For each multiplier mu, the top eigenvector of the pencil (G, A + mu I) gives an
exact point (alpha, k, dk/dalpha), up to rounding.  Usage: survey.py MODE SEED COUNT, with MODE = array, random or rank1.
Two choices of w0 (which fixes theta2) are tested: an optimal w0 and the scaled principal eigenvector of G."""
import sys, numpy as np, scipy.linalg as L
GRID = np.logspace(-7, 7, 900)

class K:
    def __init__(self, A, G, eta):
        self.A, self.G, self.eta, self.n = A, G, eta, len(A)
        g, U = L.eigh(G); u = U[:, -1]
        self.t1 = 1/(1-eta/g[-1]**.5)**2; self.lam = L.eigh(G, A, eigvals_only=True)[-1]
        self.v1 = np.vdot(u, A@u).real/(g[-1]**.5-eta)**2                    # cost of the scaled principal eigenvector; at least k(theta1)
        self.mu = GRID*np.trace(A).real/self.n
        P = [self.pencil(m) for m in self.mu]; self.nu = np.array([p[0] for p in P]); self.c = np.array([p[1] for p in P])
        y = eta*self.c**.5; ok = (y < 1); s = 1/(1-y[ok]); mu, nu, c = self.mu[ok], self.nu[ok], self.c[ok]
        self.a, self.k, self.d = (x[::-1] for x in (s*s, s*s*(nu-mu*c), nu-mu/eta**2*y[ok]))   # alpha increases
    def pencil(self, mu):
        e, V = L.eigh(self.G, self.A+mu*np.eye(self.n), subset_by_index=[self.n-1]*2); v = V[:, 0]
        return 1/e[0], np.vdot(v, v).real/np.vdot(v, self.G@v).real
    def at(self, al):
        """(k, dk/dalpha) at a given alpha: bisection for the multiplier with c(mu) = C(alpha)/alpha."""
        s = al**.5; t = ((1-1/s)/self.eta)**2; i = np.searchsorted(-self.c, -t)      # c is nonincreasing in mu
        lo = self.mu[i-1] if i > 0 else 0.; hi = self.mu[i] if i < len(self.mu) else self.mu[-1]
        if i == 0 and self.pencil(0.)[1] <= t: return al/self.lam, 1/self.lam
        for _ in range(45):
            m = (lo*hi)**.5 if lo > 0 else hi/2
            if self.pencil(m)[1] > t: lo = m
            else: hi = m
        nu = self.pencil(hi)[0]; return nu*al-hi*(s-1)**2/self.eta**2, nu-hi/self.eta**2*(1-1/s)
    def root(self, a, b):
        """A sign change of dk/dalpha between a and b."""
        sa = self.at(a)[1] > 0
        for _ in range(40):
            m = (a+b)/2
            if (self.at(m)[1] > 0) == sa: a = m
            else: b = m
        return (a+b)/2

def study(A, G, eta):
    q = K(A, G, eta); inside = lambda t2: (q.a > q.t1) & (q.a < t2); res = []
    best = min(q.k.min(), q.v1)
    for t2 in (q.lam*best, q.lam*q.v1):
        t2 = max(t2, q.t1); m = inside(t2); a, k, d = q.a[m], q.k[m], q.d[m]
        if len(a) < 2: res.append((0, 1, 1.)); continue
        ke, de = q.at(t2); a, k, d = np.append(a, t2), np.append(k, ke), np.append(d, de)
        drop = (np.maximum.accumulate(d)-d).max()*q.lam                       # fall of the slope, in units of 1/lambda_max(A^-1 G)
        up = [i for i in range(len(d)-1) if d[i] > 0 >= d[i+1]]; tops = [q.root(a[i], a[i+1]) for i in up]
        edges = [q.t1, *tops, t2]; valley = []
        for lo, hi in zip(edges, edges[1:]):
            w = (a >= lo) & (a <= hi); valley.append(min([*k[w], *([q.v1] if lo == q.t1 else [])], default=np.inf))
        start = (q.t1+t2)/2; j = sum(t < start for t in tops)
        res.append((drop, len(valley), valley[j]/min(valley)))
    return [x for r in res for x in r]

def cases(mode, seed, N):
    rng = np.random.default_rng(seed); cn = lambda n, m: (rng.normal(size=(n, m))+1j*rng.normal(size=(n, m)))/2**.5
    th = np.deg2rad(np.linspace(-90, 90, 361)); S = np.exp(1j*np.pi*np.outer(np.arange(10), np.sin(th)))
    def src(c0, w): p = np.exp(-(th-np.deg2rad(c0))**2/2/np.deg2rad(w)**2); return (S*(p/p.sum()))@S.conj().T
    for _ in range(N):
        if mode == 'array':   # 10 elements, 20 snapshots, unit noise, interference 10 dB, gamma = 10, eta = 0.3 sqrt(tr Rs)
            snr = 10**rng.uniform(-1, 2.5); Rs = snr*src(30, rng.uniform(1, 8)); C = Rs+10*src(rng.uniform(-60, 60), rng.uniform(1, 10))+np.eye(10)
            X = np.linalg.cholesky(C)@cn(10, 20); A = X@X.conj().T/20+10*np.eye(10); G = snr*src(30+rng.uniform(-6, 6), rng.uniform(1, 8)); eta = .3*np.trace(G).real**.5
        else:
            n = int(rng.integers(2, 7)); X = cn(n, n); A = X@np.diag(10**rng.uniform(-1.5, 1.5, n))@X.conj().T
            Y = cn(n, 1 if mode == 'rank1' else n); G = Y@Y.conj().T; eta = rng.uniform(.05, .95)*L.eigvalsh(G)[-1]**.5
        yield A, G, eta

if __name__ == '__main__':
    mode, seed, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    o = np.array([study(*c) for c in cases(mode, seed, N)]); f = lambda x: '%d/%d' % tuple(x)
    print(mode, seed, 'cases=%d (optimal w0 / principal eigenvector w0): nonconvex=%s several_valleys=%s trapped=%s worst_ratio=%.4f/%.4f' % (
        N, f((o[:, [0, 3]] > 1e-4).sum(0)), f((o[:, [1, 4]] > 1).sum(0)), f((o[:, [2, 5]] > 1.0001).sum(0)), *o[:, [2, 5]].max(0)))
