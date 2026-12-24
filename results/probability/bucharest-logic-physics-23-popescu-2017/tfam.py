# Exact check of T(1/2) on 2 pi f = 1 + a cos x + c cos 2x (Q = 0), arXiv 1511.05274 Conj. 1.
# Wt^2 = Var_s(G^{-1}(s) - 2 pi s) = <y^2 g> - <y g>^2 with y(x) = x - 2 pi G(x) = -a sin x - (c/2) sin 2x, g = 2 pi f.
from fractions import Fraction as F
import math
def avg(fn, N=4096):  # exact for trig polys of degree < N
    return math.fsum(fn(2*math.pi*k/N) for k in range(N))/N
for a, c in [(0.7,-0.25),(0.7,0.3),(1.0,0.0),(0.5,-0.2),(0.3,0.1)]:
    g = lambda x: 1 + a*math.cos(x) + c*math.cos(2*x)
    y = lambda x: -a*math.sin(x) - c/2*math.sin(2*x)
    W = avg(lambda x: y(x)**2*g(x)) - avg(lambda x: y(x)*g(x))**2
    E = a*a/4 + c*c/8
    print(f"a={a} c={c}: Wt^2={W:.12f} (formula a^2/2+c^2/8={a*a/2+c*c/8:.12f})  E-Wt^2/2={E-W/2:.3e} (formula c^2/16={c*c/16:.3e})")
