"""Theorem 2 for axisymmetric structures: high angular modes always scatter, with the sign of the outer edge (raised: positive phase, dug: negative phase)."""
import numpy as np; from rings import solve
rng = np.random.default_rng(3); bad = 0; worst = 0; cnt = 0
for i in range(150):
    m = rng.integers(1, 6); cyl = float(rng.choice([0, .5])); r = cyl+np.cumsum(rng.uniform(.15, .6, m)); d = rng.uniform(.15, 2., m); d[-1] = rng.choice([rng.uniform(.2, .9), rng.uniform(1.1, 2.)]); ri = [(float(a), float(b)) for a, b in zip(r, d)]; K = float(rng.uniform(.3, 3.)); s = np.sign(1-d[-1])
    ns = list(range(26)); f = lambda n: float(solve(ri, 1., K, n, M=24, cyl=cyl)); t = [f(n) for n in ns]
    if np.sign(t[-6:]).tolist() != [s]*6: ns += list(range(26, 80, 3)); t += [f(n) for n in ns[26:]]                # a narrow outer ring needs higher modes
    good = np.sign(t) == s; n0 = 0 if good.all() else ns[int(np.where(~good)[0].max())]+1; worst = max(worst, n0); bad += not good[-6:].all(); cnt += 1
print('PASS' if not bad else 'FAIL', f'{cnt} random structures (1 to 5 rings, with or without a cylinder): from some mode on (at most n = {worst}), the phase has the sign of the outer edge and is not zero')
