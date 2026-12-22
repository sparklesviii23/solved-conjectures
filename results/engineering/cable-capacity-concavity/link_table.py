"""Floating-point table: does the best launch profile lie inside the region of Theorem B?

Needs numpy and scipy. The gain profiles are smooth test shapes, not measured data.
"""
import sys
import numpy as np
from scipy.optimize import linprog, minimize

PLANCK = 6.62607015e-34  # J s
SPANS, OUTPUT_DBM, LOSS_DB, NF_DB = 12, 13.0, 16.5, 4.75
BIN_HZ, CARRIER_HZ = 50e9, 193.5e12


def noise_ratio():
    """c: input-referred noise power per bin after span loss, divided by the output power."""
    noise = 10**(NF_DB/10)*PLANCK*CARRIER_HZ*BIN_HZ*10**(LOSS_DB/10)
    return noise/(1e-3*10**(OUTPUT_DBM/10))


def bins_of(a):
    """Signal bins, then the empty bins between them, which carry noise only."""
    return np.concatenate([a, (a[1:] + a[:-1])/2])


def matrix(a, c):
    """Matrix M of Lemma 1, with p measured in units of the output power."""
    s, M, bins = [np.ones(len(a))], np.zeros((len(a), len(a))), bins_of(a)
    for i in range(1, SPANS + 1):
        M += c*np.outer(a**(1 - i), s[i-1])
        s.append(a**i + sum(c*(bins**(i-l+1)).sum()*s[l-1] for l in range(1, i + 1)))
    return M


def simulate(p, a, c):
    """Span-by-span simulation, independent of Lemma 1."""
    b = bins_of(a)
    S, W = np.concatenate([p, 0*a[1:]]), 0*b
    for _ in range(SPANS):
        S, W = S*b, (W + c)*b
        g = 1/(S.sum() + W.sum()); S, W = S*g, W*g
    return S[:len(p)]/W[:len(p)]


def best_r(M):
    """Largest r with r v_k q_j <= M_kj <= v_k q_j, from a linear program in logarithms."""
    K, L, A, b = len(M), np.log(M), [], []
    for k in range(K):
        for j in range(K):
            row = np.zeros(2*K + 1); row[[k, K + j]] = -1; A.append(row); b.append(-L[k, j])
            row = np.zeros(2*K + 1); row[[k, K + j]] = 1; row[-1] = -1; A.append(row); b.append(L[k, j])
    cost = np.zeros(2*K + 1); cost[-1] = 1
    return np.exp(-linprog(cost, A_ub=np.array(A), b_ub=b, bounds=[(None, None)]*(2*K) + [(0, None)]).fun)


def threshold(M):
    r, K = best_r(M), len(M)
    X = 2/(K*r*r*np.diag(M).min())
    return r, max(2*(1 - r)/r - 1, (-1 + np.sqrt(1 + 4*X))/2)


def loss(u, M):
    p = np.exp(u); l = M@p; s = p/l; g = s/(1 + s)
    return -np.log1p(s).sum(), -(g - p*(M.T@(g/l)))


def main():
    rng, K, dB, ok = np.random.default_rng(3), 40, lambda v: 10*np.log10(v), True
    x, c = np.linspace(-1, 1, K), noise_ratio()
    print(f"c = {c:.4e}")
    print("shape  dB/amp      r  threshold dB  optimum min SNR dB  in B  in A  model error  spread (bits)")
    for name, shape in (("tilt", x/2), ("peak", np.exp(-x**2/.02))):
        for ripple in (0, .1, .25, .5, 1., 1.5):
            a = 10**(ripple*shape/10); M = matrix(a, c); r, S = threshold(M)
            runs = [minimize(loss, rng.normal(0, 2, K), args=(M,), jac=True, method="L-BFGS-B",
                             options=dict(maxiter=4000, ftol=1e-15, gtol=1e-10)) for _ in range(6)]
            p = np.exp(runs[0].x); p /= p.sum(); s = p/(M@p)
            err = abs(simulate(p, a, c)/s - 1).max(); spread = np.ptp([q.fun for q in runs])/np.log(2)
            in_b, in_a = s.min() >= S, bool(((1 + s)**2 >= 1 + 1/np.diag(M)).all())
            ok &= bool(in_b) and err < 1e-10 and spread < 1e-6
            print(f"{name}   {ripple:6.2f}  {r:5.3f}  {dB(S):12.2f}  {dB(s.min()):18.2f}  {'yes' if in_b else 'no':>4}"
                  f"  {'yes' if in_a else 'no':>4}  {err:11.1e}  {spread:13.1e}")
    print("PASS" if ok else "FAIL")
    return ok


if __name__ == "__main__":
    sys.exit(not main())
