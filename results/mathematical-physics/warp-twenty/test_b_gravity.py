"""Result 5: Einstein-frame identity for f(R) and scalar-tensor gravity. Result 9: shifted cavity is flat and its time lines are straight."""
import sympy as sp, sys
bad = 0; X = t, x, y, z = sp.symbols('t x y z'); R = sp.Rational; D = sp.diff
def chris(g):
    gi = g.inv(); return [[[sum(gi[a, d]*(D(g[d, c], X[e])+D(g[d, e], X[c])-D(g[c, e], X[d])) for d in range(4))/2 for c in range(4)] for e in range(4)] for a in range(4)]
def ricci(Ga, pt): return sp.Matrix(4, 4, lambda c, e: sum(D(Ga[a][c][e], X[a])-D(Ga[a][c][a], X[e]) for a in range(4)).subs(pt)+sum((Ga[a][a][d]*Ga[d][c][e]-Ga[a][e][d]*Ga[d][c][a]).subs(pt) for a in range(4) for d in range(4)))
g = sp.diag(-1-x**2/5, 1+t*x/7, 1+y*z/9+t**2/11, 1+x*y/8); g[0, 1] = g[1, 0] = y/6; F = 1+x*t/4+y**2/5+z*x/9; pt = {t: R(1, 2), x: R(1, 3), y: R(1, 4), z: R(-1, 5)}
Ga = chris(g); Rg = ricci(Ga, pt); Rt = ricci(chris(F*g), pt); G = g.subs(pt)
k3 = [R(2, 3), R(1, 2), R(-3, 4)]; k0 = sp.symbols('k0'); k0 = max(sp.solve(sum(G[i, j]*([k0]+k3)[i]*([k0]+k3)[j] for i in range(4) for j in range(4)), k0)); k = sp.Matrix([k0]+k3); q = lambda M: (k.T*M*k)[0]
H = sp.Matrix(4, 4, lambda a, b: (D(F, X[a], X[b])-sum(Ga[c][a][b]*D(F, X[c]) for c in range(4))).subs(pt)); kF = sum(k[a]*D(F, X[a]).subs(pt) for a in range(4)); f0 = F.subs(pt)
e = float(sp.N(q(Rt)-(q(Rg)-q(H)/f0+R(3, 2)*(kF/f0)**2), 20)); print('R~_kk - [R_kk - (DDF)_kk/F + (3/2)(k.dlnF)^2] = %.1e' % abs(e)); bad += abs(e) > 1e-15
b = sp.symbols('b'); N = sp.symbols('N', positive=True); g = sp.Matrix([[-N**2+b**2, -b, 0, 0], [-b, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]); print('cavity with constant lapse and shift: Christoffel symbols all zero:', all(v == 0 for A in chris(g) for B in A for v in B)); bad += any(v != 0 for A in chris(g) for B in A for v in B)
u = t*sp.sqrt(N**2-b**2)+b*x/sp.sqrt(N**2-b**2); w = x*N/sp.sqrt(N**2-b**2); e = sp.simplify(-D(u, t)**2+D(w, t)**2-g[0, 0]), sp.simplify(-D(u, x)*D(u, t)+D(w, x)*D(w, t)-g[0, 1]), sp.simplify(-D(u, x)**2+D(w, x)**2-1); print('new time and length coordinates remove the shift: errors', e); bad += any(v != 0 for v in e)
print('b:', 'FAIL' if bad else 'PASS'); sys.exit(int(bad > 0))
