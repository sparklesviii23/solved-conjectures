"""Float exploration for task 1: polar single-triple region at v=3/4.
d_i = (sqrt G)_ii ; pass iff min_i d_i^2 >= 11/12."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar, minimize
rng = np.random.default_rng(1)
C = 11/12
t0 = (np.sqrt(88)-1)/24

def gram(t1, t2, t3, c):
    # |G_23|=t1, |G_13|=t2, |G_12|=t3, Bargmann phase phi with cos phi = c
    ph = np.exp(1j*np.arccos(np.clip(c, -1, 1)))
    G = np.array([[1, t3, t2], [t3, 1, t1*ph], [t2, np.conj(t1*ph), 1]], complex)
    return G

def dvec(t1, t2, t3, c):
    G = gram(t1, t2, t3, c)
    w, U = np.linalg.eigh(G)
    if w[0] < -1e-12: return None
    w = np.clip(w, 0, None)
    return np.real(np.einsum('ik,k,ik->i', U, np.sqrt(w), U.conj()))

def dformula(t1, t2, t3, c):
    e = 3-(t1*t1+t2*t2+t3*t3); D = 1-(t1*t1+t2*t2+t3*t3)+2*t1*t2*t3*c
    lam = np.clip(np.roots([1, -3, e, -D]).real, 0, None); r = np.sqrt(lam)
    s = r.sum(); q = r[0]*r[1]+r[0]*r[2]+r[1]*r[2]; rr = np.sqrt(max(D, 0))
    return np.array([s-(s*q-rr)*((1+q)**2-t*t)/(D+q*e+3*q*q+q**3) for t in (t1, t2, t3)])

# 1. formula check + monotonicity in cos(phi) + min opposite smallest t + spectral bound
bad = [0, 0, 0, 0, 0]; n = 0; tight = 1e9
for _ in range(40000):
    t = rng.uniform(0, 1, 3); c = rng.uniform(-1, 1)
    d = dvec(*t, c)
    if d is None: continue
    n += 1
    if np.abs(d-dformula(*t, c)).max() > 1e-7: bad[0] += 1
    if np.argmin(d) != np.argmin(t) and abs(np.sort(d)[0]-d[np.argmin(t)]) > 1e-9: bad[1] += 1
    c2 = rng.uniform(c, 1); d2 = dvec(*t, c2)
    if d2 is not None and (d2 < d-1e-9).any(): bad[2] += 1
    lam = np.linalg.eigvalsh(gram(*t, c)).clip(0); a, b = np.sqrt(lam[0]), np.sqrt(lam[2])
    sb = (1+a*b)/(a+b)
    if d.min() < sb-1e-9: bad[3] += 1
    tight = min(tight, d.min()-sb)
    rho = t[1]**2+t[2]**2  # row 0 sees t3,t2
    if d[0] < 1/np.sqrt(1+rho)-1e-9: bad[4] += 1
print("samples", n, "violations [formula, argmin, mono-phase, spectral, hoelder]", bad, "min slack spectral", tight)

# 2. monotone decreasing in each t at phase pi
viol = 0; n = 0
for _ in range(40000):
    t = rng.uniform(0, 1, 3); d = dvec(*t, -1)
    if d is None: continue
    k = rng.integers(3); t2 = t.copy(); t2[k] *= rng.uniform(0, 1); d2 = dvec(*t2, -1)
    n += 1
    if d2 is None or (d2 < d-1e-9).any(): viol += 1
print("phase-pi monotone-in-t samples", n, "violations", viol)

# 3. sections of the phase-pi boundary
def m(t1, t2, t3, c=-1):
    d = dvec(t1, t2, t3, c); return -1 if d is None else d.min()**2-C
print("t0", t0, "equal-t root", brentq(lambda t: m(t, t, t), 0.1, 0.45))
print("(t,0,0) root", brentq(lambda t: m(t, 0, 0), 0.1, 0.9), "sqrt(11)/6", np.sqrt(11)/6)
print("(t,t,0) root", brentq(lambda t: m(t, t, 0), 0.1, 0.6), "sqrt(11/72)", np.sqrt(11/72))
print("equal-t phase 0 root", brentq(lambda t: m(t, t, t, 1), 0.1, 0.49), (1+np.sqrt(88))/24)
print("table: for (t1=t2=a), max t3 at phase pi / phase pi/2 / phase 0")
for a in [0.0, 0.1, 0.2, 0.3, 0.33, t0, 0.37, 0.39]:
    row = []
    for c in (-1, 0, 1):
        f = lambda z: m(z, a, a, c)   # t1 = z is opposite vertex 0; min is at vertex with two largest
        try: row.append(brentq(f, 0, 0.999)) if f(0) > 0 else row.append(float('nan'))
        except ValueError: row.append(1.0)
    print("  a=%.4f" % a, ["%.5f" % x for x in row])

# 4. sharp constants: min sum t^2 on failing set (any phase => phase pi), and sup D on failing set
def sig_obj(p):
    a, b = p  # direction on sphere, find boundary radius
    u = np.abs(np.array([np.cos(a)*np.cos(b), np.sin(a)*np.cos(b), np.sin(b)]))
    f = lambda r: m(*(r*u))
    r = brentq(f, 1e-6, 1.0) if f(1.0) < 0 else 1.0
    return r*r
best = min((minimize(sig_obj, rng.uniform(0, np.pi/2, 2), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13)) for _ in range(30)), key=lambda r: r.fun)
a, b = best.x; u = np.abs(np.array([np.cos(a)*np.cos(b), np.sin(a)*np.cos(b), np.sin(b)]))
print("sigma* = min sum t^2 on boundary (phase pi):", best.fun, "at t =", np.sqrt(best.fun)*u, " 11/36 =", 11/36, " 3 t0^2 =", 3*t0*t0)

# spectral formulation: eigen deviations k1<=k2<=k3, sum 0
def chord(l, h):
    a, b = np.sqrt(max(l, 0)), np.sqrt(h); return (1+a*b)/(a+b)
def spec_sigma():
    # sigma = k1^2+k1k3+k3^2 ; minimise sigma s.t. chord^2 = C
    out = []
    for k1 in np.linspace(-0.999, -0.01, 4000):
        f = lambda k3: chord(1+k1, 1+k3)**2-C
        lo = max(-k1/2, 1e-9); hi = min(-2*k1, 2.0)
        if f(lo) > 0 and f(hi) < 0:
            k3 = brentq(f, lo, hi); out.append((k1*k1+k1*k3+k3*k3, k1, k3, (1+k1)*(1+k3)*(1-k1-k3)))
        elif f(lo) <= 0: out.append((k1*k1+k1*lo+lo*lo, k1, lo, (1+k1)*(1+lo)*(1-k1-lo)))
    return out
S = spec_sigma()
print("spectral: min sigma on fail-set", min(S)[:3], " max D on fail-set", max(S, key=lambda z: z[3]))
