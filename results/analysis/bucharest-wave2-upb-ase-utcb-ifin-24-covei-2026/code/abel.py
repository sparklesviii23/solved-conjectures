# y' = y^3 - y^2 - y + x/(x+1), y(0)=0  (double-root "Case 3" quoted in arXiv 2605.02831 Sec. 7.4)
# Prints sqrt(2(x+1))*(1-y), sqrt(2(x+1))*(1-E), and x*(E-y). RK4 with h and h/2.
import math
F = lambda x, y: y**3 - y*y - y + x/(x+1)
def E(x):  # root in (0,1) of (y-1)^2(y+1) = 1/(x+1), bisection on decreasing p
    lo, hi = 0.0, 1.0
    for _ in range(200):
        m = (lo+hi)/2
        if (m-1)**2*(m+1) - 1/(x+1) > 0: lo = m
        else: hi = m
    return (lo+hi)/2
def run(h, X):
    x, y = 0.0, 0.0; res = {}; marks = [10, 100, 1000, 10000, 100000]
    while x < X - 1e-9:
        k1 = F(x,y); k2 = F(x+h/2, y+h/2*k1); k3 = F(x+h/2, y+h/2*k2); k4 = F(x+h, y+h*k3)
        y += h/6*(k1+2*k2+2*k3+k4); x += h
        for m in marks:
            if abs(x-m) < h/2: res[m] = y
    return res
a = run(0.02, 100000); b = run(0.01, 100000)
for m in sorted(a):
    y = a[m]; e = E(m)
    print(f"x={m:>6}: y={y:.10f} (h/2 diff {abs(y-b[m]):.1e})  sqrt(2(x+1))(1-y)={math.sqrt(2*(m+1))*(1-y):.6f}  sqrt(2(x+1))(1-E)={math.sqrt(2*(m+1))*(1-e):.6f}  x(E-y)={m*(e-y):.6f}")
