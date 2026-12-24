# Phase-selection certificate for part (A) of proof_H.md.
# theta_I = arg(t_c)/(2 pi) (certified enclosure from krawczyk.py / r4_cert.py). For ETA it finds L such that the
# L points {j theta_I mod 1}, 0 <= j < L, leave no gap longer than g, with exp(F_c ETA) cos(pi g) > 1.
# Replay: python3 gap_cert.py
import mpmath as mp
from mpmath import iv
iv.dps = 40
TH = iv.mpf(['0.267642277984266212543074143188080037870989651', '0.267642277984266212543074143188080037871736014'])   # krawczyk.py enclosure, widened outward by 1e-43
FC = iv.mpf(['0.912630869742600440250291740329949196610466601', '0.912630869742600440250291740329949196617974352'])   # krawczyk.py enclosure, widened outward by 1e-43
def _check_against_krawczyk(names_vals):
    # the hard-coded intervals must contain the enclosures certified by krawczyk.py (written to krawczyk_ideal.txt)
    import os
    fn = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'krawczyk_ideal.txt')
    with mp.workdps(80):   # exact comparison: the iv endpoints are binary numbers, the file values 45-digit decimals
        E = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open(fn)}
        for nm, X in names_vals:
            a, b = E[nm]
            assert mp.mpf(X.a) <= a and b <= mp.mpf(X.b), 'hard-coded %s does not contain the krawczyk.py enclosure' % nm
_check_against_krawczyk((('theta', TH), ('Fc', FC)))
ETA = iv.mpf('0.002')
target = mp.acos(mp.exp(-mp.mpf(FC.a)*mp.mpf(ETA.a)))/mp.pi*mp.mpf('0.999')   # search target; final check is rigorous
def maxgap(L):
    pts = []
    for j in range(L):
        x = j*TH; f = x - iv.mpf(int(mp.floor(x.a)))
        assert mp.floor(x.a) == mp.floor(x.b), 'fractional part not certified'
        pts.append(f)
    pts.sort(key=lambda z: z.a)
    for a, b in zip(pts, pts[1:]): assert a.b < b.a, 'order not certified'
    gaps = [b.b - a.a for a, b in zip(pts, pts[1:])] + [1 + pts[0].b - pts[-1].a]
    return max(gaps)
L = 2
while True:
    g = maxgap(L)
    if g < target: break
    L += 1
print('ETA = %s: need max gap < %s;  L = %d points give max gap %s' % (ETA.a, mp.nstr(target, 8), L, mp.nstr(g, 8)))
print('  check exp(F_c ETA) cos(pi g) - 1 = %s > 0' % mp.nstr((iv.exp(FC*ETA)*iv.cos(iv.pi*g) - 1).a, 6))
assert (iv.exp(FC*ETA)*iv.cos(iv.pi*g) - 1).a > 0
print('gap_cert: OK')
