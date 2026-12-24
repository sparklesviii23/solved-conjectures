"""Join tests in L = H ⊓ H for the exact-factorization brace H = H4 # kZ2 (reform.md, Section 5)."""
import itertools, sys, time
import numpy as np
from brace_engine import Model, scan
from ef_brace import H, comod, IDX

Mo = Model(H)
maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 2
P = np.array([[1, 1], [1, 2]], dtype=object); Pi = np.array([[2, -1], [-1, 1]], dtype=object)
conj = lambda r: [Pi.dot(m).dot(P) for m in r]
R = {(a, c): Mo.comodule_rep(comod(a, c)) for a in (0, 1) for c in (0, 1)}
one = Mo.comodule_rep([[{IDX[(0, 0, 0)]: 1}]])
hh = Mo.comodule_rep([[{IDX[(0, 0, 1)]: 1}]])     # grouplike h
gg = Mo.comodule_rep([[{IDX[(1, 0, 0)]: 1}]])     # grouplike g

# sanity: reps of B* (check multiplicativity on letters)
def check_rep(r):
    n = H.n
    for i, j in itertools.product(range(n), repeat=2):
        lhs = r[i].dot(r[j])
        rhs = sum((c * r[k] for k in range(n) for (c, p, q) in H.cop[k] if (p, q) == (i, j)), np.zeros_like(r[0]))
        if not np.array_equal(np.array(lhs, dtype=np.int64), np.array(rhs, dtype=np.int64)):
            return False
    return True
print('rep checks:', [check_rep(R[k]) for k in R], check_rep(conj(R[(0, 0)])), check_rep(one))

t0 = time.time()
print('-- controls')
scan(Mo, 'diag^3', Mo.diag(R[(0, 0)]), Mo.diag(conj(R[(0, 1)])), Mo.diag(R[(1, 1)]), maxlen)
scan(Mo, 'tens^3', Mo.tens(R[(0, 0)], one), Mo.tens(one, R[(0, 1)]), Mo.tens(R[(1, 0)], one), maxlen)
for k1, k2 in [((0, 0), (0, 0)), ((0, 0), (0, 1)), ((0, 1), (1, 1))]:
    G = Mo.generic(R[k1], conj(R[k2]))
    scan(Mo, f'generic {k1},{k2}', G, G, G, maxlen)
print('-- single-slot mixtures (E_diag, E_tens)')
Ds = [Mo.diag(R[(0, 0)]), Mo.diag(R[(0, 1)]), Mo.diag(conj(R[(1, 1)]))]
Ts = [Mo.tens(R[(0, 1)], one), Mo.tens(one, R[(0, 0)]), Mo.tens(hh, R[(1, 1)]), Mo.tens(R[(0, 1)], gg)]
for (x, y, z) in itertools.product(range(3), repeat=3):
    pool = [('D', Ds), ('T', Ts)]
    for kinds in itertools.product('DT', repeat=3):
        if len(set(kinds)) == 1:
            continue
        reps = [(Ds if kd == 'D' else Ts)[(x, y, z)[i] % (3 if kd == 'D' else 4)] for i, kd in enumerate(kinds)]
        scan(Mo, f'{kinds} {(x, y, z)}', *reps, maxlen=maxlen)
    break
print('-- products in slot 1 / slot 2')
prods = [('D0·T1', Mo.prod(Ds[0], Ts[1], 'dot')), ('T1·D0', Mo.prod(Ts[1], Ds[0], 'dot')),
         ('D1·T2', Mo.prod(Ds[1], Ts[2], 'dot')), ('T2·D2', Mo.prod(Ts[2], Ds[2], 'dot')),
         ('T0·T1', Mo.prod(Ts[0], Ts[1], 'dot')), ('D0∘T1', Mo.prod(Ds[0], Ts[1], 'circ')),
         ('T1∘D0', Mo.prod(Ts[1], Ds[0], 'circ'))]
for nm, Rp in prods:
    for (n2, R2, R3) in [('D1,T0', Ds[1], Ts[0]), ('T1,D2', Ts[1], Ds[2]), ('D0,D2', Ds[0], Ds[2]), ('T0,T3', Ts[0], Ts[3])]:
        scan(Mo, f'slot1 {nm} | {n2}', Rp, R2, R3, maxlen)
    for (n1, R1, R3) in [('D1', Ds[1], Ts[0]), ('T1', Ts[1], Ds[2])]:
        scan(Mo, f'slot2 {n1} | {nm}', R1, Rp, R3, maxlen)
print(f'time {time.time() - t0:.1f}s')
