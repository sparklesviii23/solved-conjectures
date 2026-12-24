"""Driver for reform_join.py: controls and product-slot join tests (reform.md, Section 5)."""
import sys, time
from reform_join import *

P = M([[1, 1], [1, 2]]); Pi = M([[2, -1], [-1, 1]])
r1 = bstar_rep(ONE, ONE)                 # 1-dim counit rep of B*
ra = bstar_rep(STD, ONE)                 # 2-dim, a std, b trivial
rb = bstar_rep(ONE, STD)                 # 2-dim, b std, a trivial
ra_c = conj_rep(ra, P, Pi); rb_c = conj_rep(rb, P, Pi)

D_a = diag_rep(ra); D_b = diag_rep(rb); D_ac = diag_rep(ra_c)
T1a = tens_rep(ra, r1); T2a = tens_rep(r1, ra); T1b = tens_rep(rb, r1); T2b = tens_rep(r1, rb)
GEN = generic_rep(ra, ra_c)

maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 2
t0 = time.time()
print('-- controls')
scan('diag,diag,diag', D_a, D_ac, D_b, maxlen)
scan('tens,tens,tens', T1a, T2b, T2a, maxlen)
scan('generic (expect nonzero)', GEN, GEN, GEN, maxlen)
print('-- single-slot mixtures')
scan('T1a,D_a,D_b', T1a, D_a, D_b, maxlen)
scan('D_a,T2a,T1b', D_a, T2a, T1b, maxlen)
print('-- product in first slot: a = u·v, u in E_diag, v in E_tens')
for nm, R1 in [('D_a·T2a', prod_rep(D_a, T2a, d_dot)), ('T2a·D_a', prod_rep(T2a, D_a, d_dot)),
               ('D_b·T1a', prod_rep(D_b, T1a, d_dot)), ('D_ac·T2b', prod_rep(D_ac, T2b, d_dot)),
               ('T1a·T2b', prod_rep(T1a, T2b, d_dot)), ('D_a∘T2b', prod_rep(D_a, T2b, d_circ))]:
    for nm2, R2, R3 in [('D_a,T2a', D_a, T2a), ('T1b,D_b', T1b, D_b), ('T2a,T2b', T2a, T2b), ('D_ac,D_b', D_ac, D_b)]:
        scan(f'{nm} | {nm2}', R1, R2, R3, maxlen)
print('-- product in second slot')
for nm, R2 in [('D_a·T2a', prod_rep(D_a, T2a, d_dot)), ('T2b·D_ac', prod_rep(T2b, D_ac, d_dot))]:
    for nm1, R1, R3 in [('D_a', D_a, T2a), ('T1a', T1a, D_b), ('D_ac', D_ac, T2b)]:
        scan(f'{nm1} | {nm}', R1, R2, R3, maxlen)
print(f'time {time.time()-t0:.1f}s')
