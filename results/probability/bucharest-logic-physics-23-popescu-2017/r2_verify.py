# Round 2 check of the identity behind the proof of Conjecture 1 (arXiv 1511.05274, Q = 0):
#   Wt^2(mu, alpha) = Var_s H(s) = 2 sum_{n>=1} |mu^(n)|^2 / n^2      (Lemma 3)
#   E(mu)          = sum_{n>=1} |mu^(n)|^2 / n                          (Lemma 1)
#   E - Wt^2/2     = sum_{n>=2} (n-1) |mu^(n)|^2 / n^2 >= 0              (Theorem)
# Var_s H is computed from the quantile function only (no Fourier), so Lemma 3 is tested independently.
import numpy as np
from scipy.integrate import quad
TP = 2*np.pi
rng = np.random.default_rng(20261224)

def varH_segments(segs):
    """segs: list of (x0, w, L) in increasing x0: the lifted quantile Q runs linearly from x0 to x0+w
    while s runs over an interval of length L (w = 0 is an atom). Exact Var over s in [0,1] of Q(s) - 2 pi s."""
    S = I1 = I2 = 0.0
    for x0, w, L in segs:
        if L <= 0: continue
        c = x0 - TP*S; a = w/L - TP
        I1 += c*L + a*L*L/2; I2 += c*c*L + c*a*L*L + a*a*L**3/3; S += L
    assert abs(S-1) < 1e-12
    return I2 - I1*I1

def fourier_sums(mhat_fn, N, chunk=200000):
    s1 = s2 = s3 = 0.0  # sum |m|^2/n, sum |m|^2/n^2, sum (n-1)|m|^2/n^2
    for st in range(1, N+1, chunk):
        n = np.arange(st, min(st+chunk, N+1), dtype=float)
        a = np.abs(mhat_fn(n))**2
        s1 += np.sum(a/n); s2 += np.sum(a/n**2); s3 += np.sum((n-1)*a/n**2)
    return s1, s2, s3

def bins_case(m):  # piecewise-constant density, M equal bins, masses m
    M = len(m); h = TP/M; x = np.arange(M)*h
    def mhat(n):
        ph = np.exp(-1j*np.outer(n, x))
        ker = (1-np.exp(-1j*n*h))/(1j*n*h)
        return (ph @ m)*ker
    return mhat, [(x[j], h, m[j]) for j in range(M)], h

worst_A = 0.0; min_ratio = np.inf
print("A. piecewise-constant densities (exact Var H; Fourier N=200000, tail bound shown)")
for trial in range(12):
    M = int(rng.choice([8, 16, 32, 64]))
    kind = trial % 4
    if kind == 0: m = rng.random(M)
    elif kind == 1: m = (rng.random(M) < 0.3)*rng.random(M); m[0] += 1e-3
    elif kind == 2: m = np.full(M, 1e-4); m[rng.integers(M)] = 1.0; m[rng.integers(M)] += 0.7
    else: m = rng.random(M)**6
    m = m/m.sum()
    mhat, segs, h = bins_case(m)
    N = 200000
    E, s2, s3 = fourier_sums(mhat, N)
    tail = 8/(3*h*h*N**3)  # |mu^(n)| <= 2/(n h): sum_{n>N} 2|mu^|^2/n^2 <= 8/(3 h^2 N^3)
    V = varH_segments(segs)
    worst_A = max(worst_A, abs(V-2*s2))
    min_ratio = min(min_ratio, E/V)
    print(f"  M={M:3d} kind={kind}: VarH={V:.12f}  2sum|m|^2/n^2={2*s2:.12f}  diff={V-2*s2:+.1e} (tail<={tail:.0e})"
          f"  E-VarH/2={E-V/2:.6e}  sum(n-1)|m|^2/n^2={s3:.6e}  E/VarH={E/V:.6f}")
print(f"  max |VarH - 2 sum| = {worst_A:.2e}; min E/VarH = {min_ratio:.6f}")

print("B. measures with atoms (E = +inf; tests Lemma 3 with jumps; Fourier N=2e6, tail <= 2/N = 1e-6)")
worst_B = 0.0
for trial in range(6):
    k = int(rng.integers(1, 5)); xs = np.sort(rng.random(k)*TP); ws = rng.random(k)
    cont = [0.0, 0.3, 0.0, 0.5, 0.2, 0.0][trial]
    ws = ws/ws.sum()*(1-cont)
    # continuous part: uniform with total mass cont, merged with atoms in x-order
    pts = sorted(list(xs) + [0.0, TP])
    segs = []
    for x, w in zip(xs, ws): segs.append((x, 0.0, w))
    # uniform part split at atom locations
    cuts = [0.0] + list(xs) + [TP]
    for a, b in zip(cuts[:-1], cuts[1:]): segs.append((a, b-a, cont*(b-a)/TP))
    segs.sort(key=lambda t: (t[0], t[1]))  # atom at x precedes the arc starting at x
    def mhat(n, xs=xs, ws=ws, cont=cont):
        return np.exp(-1j*np.outer(n, xs)) @ ws  # uniform part has mu^(n) = 0 for n >= 1
    N = 2000000
    _, s2, _ = fourier_sums(mhat, N)
    V = varH_segments(segs)
    worst_B = max(worst_B, abs(V-2*s2))
    print(f"  atoms={k} cont={cont}: VarH={V:.9f}  2sum={2*s2:.9f}  diff={V-2*s2:+.1e}")
print(f"  max |VarH - 2 sum| = {worst_B:.2e} (expected <= 1e-6)")

print("C. smooth densities: E by direct log-kernel quadrature vs Fourier; Var H by numerical quantiles")
for (A, B, C, D) in [(0.9, 0.0, 0.0, 0.0), (0.6, 0.3, 0.05, 0.0), (0.0, 0.0, 0.0, 6.0), (0.4, -0.2, 0.0, 3.0)]:
    # f = exp(D cos x) * (1 + A cos x + B sin 2x + C cos 3x), normalised (all positive here)
    g = lambda x: np.exp(D*np.cos(x))*(1 + A*np.cos(x) + B*np.sin(2*x) + C*np.cos(3*x))
    K = 1 << 14; xg = np.arange(K)*TP/K; fv = g(xg); fv = fv/(fv.mean()*TP)  # density wrt du
    ch = np.fft.fft(fv)/K*TP                      # mu^(n) = int e^{-inx} f dx (spectrally exact)
    n = np.arange(1, K//2); mh = ch[1:K//2]
    E_f = np.sum(np.abs(mh)**2/n); V_f = 2*np.sum(np.abs(mh)**2/n**2)
    # direct E: autocorrelation r(t) = int f(x) f(x+t) dx, E = -int_0^{2pi} log(2 sin(t/2)) r(t) dt
    r = np.real(np.fft.ifft(np.abs(ch)**2))*K/TP  # r on grid, smooth periodic
    rhat = np.fft.fft(r)/K
    def rfun(t):
        kk = np.fft.fftfreq(K, 1/K)
        return float(np.real(np.sum(rhat*np.exp(1j*kk*t))))
    E_d = -quad(lambda t: np.log(2*np.sin(t/2))*rfun(t), 0, TP, limit=400, points=[np.pi])[0]
    # Var H from quantiles: G on fine grid by cumulative trapezoid, invert by interpolation
    Kq = 1 << 18; xq = np.arange(Kq+1)*TP/Kq; fq = g(xq); Gq = np.concatenate([[0], np.cumsum((fq[1:]+fq[:-1])/2)]); Gq /= Gq[-1]
    s = (np.arange(Kq)+0.5)/Kq; Q = np.interp(s, Gq, xq); H = Q - TP*s
    V_q = H.var()
    print(f"  A={A} B={B} C={C} D={D}: E_direct={E_d:.9f} E_fourier={E_f:.9f} | VarH_quantile={V_q:.9f} 2sum={V_f:.9f}"
          f" | E/VarH={E_f/V_f:.6f}")
