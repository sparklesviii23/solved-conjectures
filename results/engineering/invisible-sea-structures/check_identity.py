"""Structures tuned to exact transparency in one angular mode: energy identity (4), and the bound of Theorem 1 (at least one negative direction)."""
from scipy.optimize import brentq; from scipy.special import jnp_zeros; from fem import Fem; from rings import roots
def tune(name, make, a, b, K, n, removed):
    x = brentq(lambda t: Fem(make(t), 1., K, n).tan(), a, b, xtol=1e-12); f = Fem(make(x), 1., K, n); t = f.tan(); l, r = f.identity(); N = f.index(); g = max(abs(l-r)/(abs(l)+1e-3), 0)
    nb = int(n == 0)+int((jnp_zeros(n, 20) < roots(K, x, 0)[0]).sum()) if removed else 99                        # Theorem 1(b): Neumann eigenvalues of the disc below k_t^2
    ok = abs(t) < 1e-6 and g < 1e-4 and (1 <= N <= nb or not removed); print('PASS' if ok else 'FAIL', f'{name}: parameter {x:.5f}, tan(phase) {t:.0e}, a(w) = {l:.7f}, right side {r:.7f}, negative directions in this mode {N}'+(f' (bound {nb})' if removed else ''), flush=True)
s = lambda t: [(1., t)]
tune('shoal, n = 0', s, .08, .09, 2., 0, True); tune('shoal, n = 1', s, .064, .07, 2., 1, True); tune('shoal, n = 2', s, .062, .068, 2., 2, True)
m = lambda d: (lambda t: [(1., d), (1.5, t)])                                              # raised disc and a dug ring: the two signs cancel
tune('raised disc and dug ring, n = 1', m(.8), 1.2, 1.5, 1., 1, False); tune('raised disc and dug ring, n = 1, longer wave', m(.6), 1.5, 2., .5, 1, False)
