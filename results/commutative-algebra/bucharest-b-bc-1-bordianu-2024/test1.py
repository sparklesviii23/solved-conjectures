from forms import *
import itertools
# candidate forms: alpha + a*T_L + c*T_{L-1} + d*T_{L-2}, test in C_{mu(L)+delta} for residues
def test(name, F, delta, res, Lmin=3):
    out = []
    for L in range(Lmin, LMAX+1):
        if L % 3 != res: continue
        out.append(inC(F(L), mu(L)+delta))
    print(name, 'res', res, 'delta', delta, 'ALL' if all(out) else 'fails at L=%s' % [L for L, o in zip([L for L in range(Lmin, LMAX+1) if L%3==res], out) if not o][:8])
for res in range(3):
    test('T_L', lambda L: T[L], 0, res, 0)
    test('T_L + t T_{L-1}', lambda L: padd(T[L], pmul(t, T[L-1])), -1, res)
    test('T_L - 1', lambda L: padd(T[L], [-1]), -1, res)
    test('T_L - 1 - w', lambda L: padd(T[L], [-1], psc(-1, W)), -1, res)
    test('T_L + T_{L-1}', lambda L: padd(T[L], T[L-1]), 0, res)
