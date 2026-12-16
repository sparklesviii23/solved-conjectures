# Radial Riccati (1.1) of arXiv 2603.27772: phi' = -r phi^2 - (N/r) phi + Q(r)/(sigma^4 r), regular branch phi(0)=cQ(0)/N.
# Dimensionless (paper normalisation; r, sigma, Q in model units). Numerical control: RK4, step h, compare h and h/2.
import math
def solve(Q, N, sigma, R=30.0, h=1e-3, r0=1e-4, phi0=None):
    c = sigma**-4
    f = lambda r, p: -r*p*p - N*p/r + c*Q(r)/r
    r = r0; p = c*Q(0.0)/N if phi0 is None else phi0
    out = {}
    marks = [5.0, 10.0, 20.0, 30.0]
    while r < R - 1e-12:
        k1 = f(r, p); k2 = f(r+h/2, p+h/2*k1); k3 = f(r+h/2, p+h/2*k2); k4 = f(r+h, p+h*k3)
        p += h/6*(k1+2*k2+2*k3+k4); r += h
        for m in marks:
            if abs(r-m) < h/2: out[m] = p
    return out
cases = {
 "Q=r^2 (L=1)": (lambda r: r*r, 1.0),
 "Q=r^2(2+sin r) (L undefined)": None,
 "Q=r^2+5 sin(r)^2 r (L=1, non-monotone)": (lambda r: r*r + 5*math.sin(r)**2*r, 1.0),
 "Q=r (L=0, Q!=0; outside Prop.5.5)": (lambda r: r, 0.0),
 "Q=1+r^2*(1-exp(-r)) (Q(0)>0, L=1)": (lambda r: 1 + r*r*(1-math.exp(-r)), 1.0),
}
N = 3
print("Conj 9.3 check: limit vs sqrt(L)/sigma^2, two step sizes")
for name, v in cases.items():
    if v is None: continue
    Q, L = v
    for sigma in (1.0, 1.2):
        a = solve(Q, N, sigma); b = solve(Q, N, sigma, h=5e-4)
        print(f"{name:45s} sigma={sigma}: phi(20)={a[20.0]:.6f} phi(30)={a[30.0]:.6f} (h/2: {b[30.0]:.6f}) predicted={math.sqrt(L)/sigma**2:.6f}")
print("\nConj 9.4 check: Q=r^2 fixed, plateau vs sigma (claim: increasing)")
for sigma in (0.8, 1.0, 1.2, 1.5, 2.0):
    a = solve(lambda r: r*r, N, sigma, R=40.0)
    print(f"sigma={sigma}: phi(30)={a[30.0]:.6f}  sqrt(L)/sigma^2={1/sigma**2:.6f}")
print("\nIndependence of initial data at r0=1 (Q=r^2, sigma=1): phi(1)=y0")
for y0 in (0.0, 0.5, 3.0, 10.0):
    a = solve(lambda r: r*r, N, 1.0, r0=1.0, phi0=y0)
    print(f"y0={y0}: phi(10)={a[10.0]:.6f} phi(30)={a[30.0]:.6f}")
