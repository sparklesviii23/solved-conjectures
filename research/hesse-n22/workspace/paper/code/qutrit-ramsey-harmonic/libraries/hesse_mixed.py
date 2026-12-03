"""Float scan: Hesse rays (fixed), arbitrary complementary costs / traces.  Random sampling + CMA-ES minimisation."""
import numpy as np, cma, json
from bloch_psi import hesse, v_bloch, plane_basis, check_tuple, v_true_local
H = hesse(); W = [plane_basis(p) for p in H]
def costs(y, mode):
    y = y.reshape(9, 4); A = []
    for i in range(9):
        if mode == 'traces':   B = np.eye(2) * np.exp(y[i, 0])
        else:
            L = np.array([[y[i, 0], 0], [y[i, 1] + 1j * y[i, 2], y[i, 3]]]); B = L @ L.conj().T
        A.append(W[i] @ B @ W[i].conj().T)
    A = np.array(A); s = np.real(np.einsum('nii->n', A)); t = s.sum() / 9
    return A / t, s / t
rng = np.random.default_rng(1)
res = {}
for mode in ('traces', 'full'):
    vals = [v_bloch(H, *costs(rng.normal(size=36), mode)) for _ in range(2000)]
    print(mode, 'random sample: min %.6f median %.6f max %.6f' % (min(vals), np.median(vals), max(vals)), flush=True)
    best = (9, None)
    for seed in range(4):
        x0 = np.tile([.7, 0, 0, .7], 9) + (0.02 if seed < 2 else 0.5) * rng.normal(size=36)
        if mode == 'traces': x0 = 0.3 * rng.normal(size=36)
        es = cma.CMAEvolutionStrategy(x0, 0.2, {'seed': seed + 1, 'verbose': -9, 'maxfevals': 15000, 'popsize': 24})
        while not es.stop():
            X = es.ask(); es.tell(X, [v_bloch(H, *costs(x, mode)) for x in X])
        print(mode, 'CMA seed', seed, 'min v_Bloch', es.result.fbest, flush=True)
        if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    A, s = costs(best[1], mode); check_tuple(H, A, np.full(9, 1 / 3))
    print(mode, 'best', best[0], 'traces', np.round(s, 4), 'true v (float, local max)', v_true_local(H, A, s, trials=30), flush=True)
    res[mode] = dict(v=float(best[0]), x=list(map(float, best[1])))
json.dump(res, open('hesse_mixed.json', 'w'))
