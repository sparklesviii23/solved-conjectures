"""Adversarial minimisation of v_Bloch over contact tuples (float numerics only)."""
import sys, json, numpy as np, cma
from multiprocessing import Pool
from bloch_psi import v_bloch, proj, check_tuple, hesse, plane_basis

def build(x, n, mode='full'):
    """x -> (psi, A, s, c).  frame: n x 3 isometry (rows sqrt(c) psi).  costs: 2x2 PSD on psi^perp."""
    Z = (x[:3 * n] + 1j * x[3 * n:6 * n]).reshape(n, 3)
    Q, _ = np.linalg.qr(Z)
    c = np.sum(np.abs(Q) ** 2, axis=1)
    psi = Q / np.sqrt(c)[:, None]
    y = x[6 * n:].reshape(n, 4)
    A = []
    for i in range(n):
        W = plane_basis(psi[i])
        if mode == 'iso':
            B = np.eye(2) * np.exp(y[i, 0])
        else:
            L = np.array([[y[i, 0], 0], [y[i, 1] + 1j * y[i, 2], y[i, 3]]])
            B = L @ L.conj().T
        A.append(W @ B @ W.conj().T)
    A = np.array(A); s = np.real(np.einsum('nii->n', A))
    tot = (c * s).sum(); A *= 3 / tot; s *= 3 / tot
    return psi, A, s, c

def run(args):
    n, seed, mode, start = args
    rng = np.random.default_rng(seed)
    dim = 10 * n
    if start == 'hesse' and n == 9:
        H = hesse() / np.sqrt(3)
        x0 = np.concatenate([H.real.ravel(), H.imag.ravel(), np.tile([.7, 0, 0, .7], n)]) + 0.05 * rng.normal(size=dim)
        sig = 0.15
    else:
        x0 = rng.normal(size=dim); sig = 0.5
    import os; kinds = tuple(os.environ.get('KINDS', 'ray,normal').split(','))
    f = lambda x: v_bloch(*build(x, n, mode)[:3], kinds=kinds)
    es = cma.CMAEvolutionStrategy(x0, sig, {'seed': seed + 1, 'verbose': -9, 'maxfevals': int(sys.argv[3]) if len(sys.argv) > 3 else 60000, 'popsize': 30, 'tolfun': 1e-12})
    while not es.stop():
        X = es.ask(); es.tell(X, [f(x) for x in X])
    xb = es.result.xbest
    return dict(n=n, seed=seed, mode=mode, start=start, v=float(es.result.fbest), x=list(map(float, xb)))

if __name__ == '__main__':
    tag = sys.argv[1]
    jobs = eval(sys.argv[2])
    with Pool(int(sys.argv[4]) if len(sys.argv) > 4 else 3) as p:
        out = p.map(run, jobs, chunksize=1)
    out.sort(key=lambda r: r['v'])
    for r in out:
        print(r['n'], r['seed'], r['mode'], r['start'], r['v'], flush=True)
    json.dump(out, open(f'adv_{tag}.json', 'w'))
