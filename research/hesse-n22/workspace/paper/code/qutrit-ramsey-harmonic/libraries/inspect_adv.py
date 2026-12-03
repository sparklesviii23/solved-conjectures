import json, sys, numpy as np
from adversary import build
from bloch_psi import v_bloch, v_true_local, check_tuple
np.set_printoptions(precision=4, suppress=True, linewidth=150)
for r in json.load(open(sys.argv[1])):
    psi, A, s, c = build(np.array(r['x']), r['n'], r['mode']); check_tuple(psi, A, c)
    G = np.abs(psi @ psi.conj().T) ** 2
    off = G[~np.eye(r['n'], dtype=bool)]
    an = [np.linalg.eigvalsh(a)[1] / max(np.trace(a).real, 1e-300) for a in A]   # middle eigenvalue / trace (1/2 = isotropic)
    print('n', r['n'], r['mode'], r['start'], 'v_Bloch %.8f' % r['v'], 'rays-only %.6f' % v_bloch(psi, A, s, kinds=('ray',)),
          '| c', np.round(np.sort(c), 3), '| s', np.round(np.sort(s), 3), '| overlap^2 range [%.4f, %.4f]' % (off.min(), off.max()),
          '| mid-eig/trace range [%.3f, %.3f]' % (min(an), max(an)),
          '| true v ~ %.6f' % (v_true_local(psi, A, s, trials=10) if len(sys.argv) > 2 else float('nan')))
