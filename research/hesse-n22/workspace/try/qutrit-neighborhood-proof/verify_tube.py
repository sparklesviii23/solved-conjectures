"""Exact sufficient tube in max ray-vector and weight distance, normalized neighbors."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt, prod
import runpy
import sys

root = Path(__file__).resolve().parent.parent
case = sys.argv[1]
mutation = len(sys.argv) > 2 and sys.argv[2] == 'mutate'
folder = 'qutrit-irreducible-frame-proof' if case == '15' else 'qutrit-ten-frame-proof'
verifier = root / folder / 'verify.py'
sys.argv = [str(verifier)] + ([] if case == '15' else [case])
g = runpy.run_path(str(verifier))
c, r, Q, data, bound = (g[key] for key in ('c','r','Q','data','bound'))
vec, mul, trans, real, det = (g[key] for key in ('vec','mul','trans','real','det'))
scale, add, sub, norm, eye = (g[key] for key in ('scale','add','sub','norm','eye'))
unit = eye(6)
def lower_sqrt(x):
    den = 10**15
    return F(isqrt(x.numerator * den**2 // x.denominator), den)
def sq(v):
    return mul(trans(v),v)[0][0]
def ceil_grid(x):
    return F(-((-x * 10**9).__floor__()), 10**9)
e = F(1,10**10)
frame = scale(unit,0)
for ci, ray in zip(c,r):
    x = vec(ray)
    assert 0 < ci <= 1 and abs(sq(x)-1) < e
    frame = add(frame,scale(mul(x,trans(x)),ci))
assert norm(sub(frame,unit)) < e
slope = [F(0) for _ in c]
cap = F(1,1000)
for t, choices in zip(g['trip'],data['rows']):
    D = det(real(trans([r[i] for i in t])))
    d = lower_sqrt(D)
    upper = d + F(1,10**15)
    C = prod(c[i] for i in t)
    mass = C * D
    lip = F(301,100)
    mass_slope = (sum(prod(c[j]+cap for j in t if j!=i) for i in t)
                  * (upper+lip*cap)**2 + C*lip*(2*upper+lip*cap))
    total = sum(F(w) for _,w,_ in choices)
    for k,w,v in choices:
        if k == 162:
            assert d > 0
            # sigma_min >= |det X|/4. Polar optimality in complex Frobenius norm.
            labels = t
            shift = 32/d
        else:
            a,b,h = (t[(k//54+j)%3] for j in range(3))
            V = vec(v)
            u = lower_sqrt(sq(mul(Q[a],V)))
            vnorm = lower_sqrt(sq(V))+F(1,10**15)
            assert u > 0
            # The line projector bound extends by norm <= 1 if projection vanishes.
            labels = (b,h)
            shift = 2+4*vnorm/u
        for i in labels:
            slope[i] += ceil_grid(F(w)/total*(mass_slope + mass*(4+shift)))
limit = min([cap]+[ci*(F(1,12)-bound)/(s+F(1,12)) for ci,s in zip(c,slope)])
rho = F((limit*10**9).__floor__(),10**9)
if rho == limit:
    rho -= F(1,10**9)
if mutation:
    rho = F((limit*10**9).__floor__()+1,10**9)
assert F(1,10**8) < rho <= cap
for ci,s in zip(c,slope):
    assert bound*ci+s*rho < (ci-rho)/12
print('EXACT_TUBE',case,len(c),rho,flush=True)
