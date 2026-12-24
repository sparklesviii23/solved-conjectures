# Post-check of the R4 certificate (proof_quot.md §4). Evidence: the segment logs qcert_R4_seg1..4.log and
# qcert_R4_junctions.log (boxes across the two R3/R4 junctions, with overlap on both sides).
# Checks: (1) every run ends with 'qcert: OK', no FAIL; (2) the certified kappa-boxes cover
# [kappa* - 0.0301, kappa* + 0.0301] (kappa* from qlib.QKS) with no gap; box ends are printed to 20 significant
# digits, and boxes are contiguous by construction (split() and bisection at the midpoint), so neighbours are
# accepted when they agree to 1e-20; (3) the boxes with a pair arc form one interval containing kappa*, every box in
# that interval has a pair arc, and G_kappakappa < 0 on all of them (the Hessian of G is used only there).
import os, sys
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from qlib import QKS
boxes = []
for name in ['qcert_R4_seg%d.log' % i for i in (1, 2, 3, 4)] + ['qcert_R4_junctions.log']:
    t = open(os.path.join(here, name)).read()
    nok = t.count('qcert: OK'); nrun = max(1, t.count('== r4seg='))
    assert nok == nrun and 'FAIL' not in t and 'Traceback' not in t, '%s not certified' % name
    for l in t.splitlines():
        if l.startswith('  BOX '):
            p = l.split(); boxes.append((Fr(p[1]), Fr(p[2]), p[3] == 'pair=1', Fr(p[4].split('=')[1])))
boxes.sort()
KS = Fr(QKS[0]); E = Fr('0.0301'); TOL = Fr(1, 10**20)
lo_need, hi_need = Fr(QKS[0]) - E, Fr(QKS[1]) + E
# merge the intervals and check that the merged cover contains [lo_need, hi_need]
cover = []
for a, b, _, _ in boxes:
    if cover and a <= cover[-1][1] + TOL: cover[-1][1] = max(cover[-1][1], b)
    else: cover.append([a, b])
seg = [c for c in cover if c[0] <= lo_need and c[1] >= hi_need]
assert seg, 'R4 not covered: merged pieces %s' % [(float(a), float(b)) for a, b in cover]
pb = [b for b in boxes if b[2]]; plo, phi = pb[0][0], pb[-1][1]
hull = [b for b in boxes if b[0] >= plo and b[1] <= phi]
assert all(b[2] for b in hull), 'box without pair arc inside the pair interval'
assert plo < KS < phi
g = max(b[3] for b in hull); assert g < 0
print('R4 post-check: %d boxes; merged cover [%.12f, %.12f] contains [kappa*-0.0301, kappa*+0.0301]; pair-arc boxes %d on '
      '[%.8f, %.8f] (contains kappa*); max G_kk upper bound there %s' % (len(boxes), float(seg[0][0]), float(seg[0][1]),
      len(pb), float(plo), float(phi), float(g)))
print('qcert_R4_post: OK')
