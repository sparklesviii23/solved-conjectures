# Extra checks on the counterexample ring of r2_verify.py:
#  (a) anti-involution N_ij^k = N_{j* i*}^{k*};  (b) independent numeric dual numbers via r2_lib.krein;
#  (c) dual numbers for every other admissible normalisation mu_1 (characters with no zero value);
#  (d) data of the three characters in the negative constant.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r2_verify import ring
from r2_lib import krein, characters
N, dual = ring(); n = len(N)
print('(a) anti-involution:', all(N[i][j][k] == N[dual[j]][dual[i]][dual[k]] for i in range(n) for j in range(n) for k in range(n)))
P, ch, d = krein(N)
neg = [(i, j, k) for i in range(n) for j in range(n) for k in range(n) if P[i, j, k].real < -1e-9]
print('(b) r2_lib dual numbers: min %.10f, number of negative p_k(i,j): %d, max |Im| %.1e' % (P.real.min(), len(neg), abs(P.imag).max()))
ch = np.array(ch)
cnt = 0; rn_any = False
for c in range(n):
    mu1 = ch[c]
    if np.min(abs(mu1)) < 1e-9: continue
    cnt += 1
    nk = (abs(ch) ** 2).sum(axis=1)
    Q = np.einsum('il,jl,kl->ijk', ch, ch, np.conj(ch) / mu1[None, :]) / nk[None, None, :]
    # the dual basis for normalisation mu_1 is the same set of characters; RN means all Q real and >= 0
    rn = (abs(Q.imag).max() < 1e-9) and (Q.real.min() > -1e-9)
    rn_any |= rn
print('(c) admissible normalisations (characters without zeros):', cnt, '; any of them gives an RN dual:', rn_any)
i, j, k = np.unravel_index(np.argmin(P.real), P.shape)
fmt = lambda v: '0' if abs(v) < 1e-9 else '%s*z50^%d' % ({1: '1', 5: 'sqrt5', 25: '5'}[round(abs(v) ** 2)], int(round(np.angle(v) / (2 * np.pi) * 50)) % 50)
names = ['a(%d,%d)' % (q // 5, q % 5) for q in range(25)] + ['X%d' % l for l in range(1, 5)] + ['y(%d,%d)' % (u, t) for u in range(1, 5) for t in range(5)]
for c in (i, j, k):
    print('(d) mu_%d:' % c, ', '.join('%s=%s' % (names[l], fmt(ch[c][l])) for l in [1, 5, 25, 26, 29, 34, 39, 44]))
