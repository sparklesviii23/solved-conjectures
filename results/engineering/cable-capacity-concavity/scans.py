"""Exploratory floating-point scans. They support statements marked as numerical and prove nothing. Needs numpy, scipy."""
import numpy as np
from scipy.optimize import minimize
from link_table import best_r

C_LINK = 4.2846e-5


def mat(a, bins, N, c):
    s, M = [np.ones(len(a))], np.zeros((len(a),)*2)
    for i in range(1, N + 1):
        M += c*np.outer(a**(1.-i), s[-1])
        s.append(a**i + sum(c*(bins**(i-l+1)).sum()*s[l-1] for l in range(1, i + 1)))
    return M


def F(p, M): return np.log1p(p/(M@p)).sum()


def grad(p, M):
    l = M@p; s = p/l
    return 1/(p + l) - M.T@(s/(1 + s)/l)


def smallest_trap_step(N, m, K=40):
    """Smallest gain step (0.05 dB grid) for which full power in m strong channels passes the derivative test."""
    for step in np.arange(.05, 8, .05):
        dB = np.zeros(2*K - 1); dB[:2*m - 1] = step
        bins = 10**(dB/10); M = mat(bins[::2], bins, N, C_LINK); p = np.r_[np.ones(m)/m, np.zeros(K - m)]
        if m > 1:
            sub = M[:m, :m]
            u = minimize(lambda u: (-F(np.exp(u), sub), -np.exp(u)*grad(np.exp(u), sub)), np.zeros(m), jac=True, method="L-BFGS-B").x
            p[:m] = np.exp(u)/np.exp(u).sum()
        if grad(p, M)[m:].max() < 0: return step


def two_channels(rng, n=20000):
    t = np.linspace(-30, 30, 2001); P = np.array([1/(1 + np.exp(t)), 1/(1 + np.exp(-t))]); used = several = 0
    for _ in range(n):
        a = np.exp(rng.normal(0, rng.choice([.05, .2, .5, 1]), 2)); M = mat(a, a, int(rng.integers(2, 40)), 10**rng.uniform(-5, 1))
        if not np.isfinite(M).all() or M.max() > 1e12: continue
        d = np.diff(np.log1p(P/(M@P)).sum(0)); d = d[abs(d) > 1e-13]; used += 1; several += ((d[:-1] < 0) & (d[1:] > 0)).any()
    return used, several


def climb(p, M):
    for _ in range(6):
        p = np.maximum(minimize(lambda x: -F(np.maximum(x, 0), M), p, jac=lambda x: -grad(np.maximum(x, 0), M), bounds=[(0, 1)]*len(p),
                                constraints=dict(type="eq", fun=lambda x: x.sum() - 1, jac=lambda x: np.ones(len(x))),
                                method="SLSQP", options=dict(maxiter=500, ftol=1e-16)).x, 0); p /= p.sum()
    return p


def theorem_c(rng, n=3000):
    met = several = low = 0
    for _ in range(n):
        K = int(rng.integers(2, 6)); a = np.exp(rng.normal(0, rng.choice([.01, .03, .1]), K))
        M = mat(a, a, int(rng.integers(2, 20)), 10**rng.uniform(-5, -1.5)); r, D = best_r(M), np.diag(M); S = r*r/(K*D.max()) - 1
        if not (S > 0 and 1 + S >= 2*(1-r)/r and S*(1+S) > 2/(K*r*r*D.min())): continue
        met += 1; v = []
        for _ in range(4):
            p = climb(rng.dirichlet(np.ones(K)*rng.choice([.3, 1])), M); g = grad(p, M)
            if g.max() < 1e-6*max(1, abs(g).max()): v.append(F(p, M)); low += (p/(M@p)).min() < S*(1 - 1e-6)
        several += len(v) > 1 and max(v) - min(v) > 1e-6
    return met, several, low


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for N in (12, 100):
        print(f"{N} spans, smallest trap step in dB:", ", ".join(f"{m} strong channels {smallest_trap_step(N, m):.2f}" for m in (1, 4, 10, 20)))
    print("2 channels: links %d, with more than one peak %d" % two_channels(rng))
    print("Theorem C conditions met: links %d, with more than one peak value %d, SNR bound violations %d" % theorem_c(rng))
