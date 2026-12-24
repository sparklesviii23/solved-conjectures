# Phase-selection certificate for part (A) of proof_quot.md (cycle quotient): theta_Q = arg(t_c)/2pi.
# Finds L such that {j theta_Q mod 1}, 0 <= j < L, has max gap g with exp(F_c ETA) cos(pi g) > 1.
# Replay: python3 qgap_cert.py
import mpmath as mp
from mpmath import iv
iv.dps = 40
TH = iv.mpf(['0.115787955486914208586492744893932466970174353', '0.115787955486914208586492744893932466975749055'])
FC = iv.mpf(['1.49842411331482793525157387197121774700983282', '1.49842411331482793525157387197121774719426146'])
ETA = iv.mpf('0.002')
target = mp.acos(mp.exp(-mp.mpf(FC.a)*mp.mpf(ETA.a)))/mp.pi*mp.mpf('0.999')
def maxgap(L):
    pts = []
    for j in range(L):
        x = j*TH; assert mp.floor(x.a) == mp.floor(x.b); pts.append(x - iv.mpf(int(mp.floor(x.a))))
    pts.sort(key=lambda z: z.a)
    for a, b in zip(pts, pts[1:]): assert a.b < b.a
    return max([b.b - a.a for a, b in zip(pts, pts[1:])] + [1 + pts[0].b - pts[-1].a])
L = 2
while maxgap(L) >= target: L += 1
g = maxgap(L); v = (iv.exp(FC*ETA)*iv.cos(iv.pi*g) - 1).a
print('ETA = 0.002: L = %d points, max gap %s, exp(F_c ETA) cos(pi g) - 1 >= %s' % (L, mp.nstr(g, 8), mp.nstr(v, 6)))
assert v > 0
print('qgap_cert: OK')
