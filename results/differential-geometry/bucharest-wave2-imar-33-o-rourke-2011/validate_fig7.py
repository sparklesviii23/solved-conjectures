"""V5: paper Fig.7-style convex loop on a hip roof (left side = roof with ridge vertices v1,v2).
Paper: long spike (b',x,c') -> C does not live on the cone (apex not enclosed); shortened spike -> lives."""
import numpy as np
from scipy.optimize import brentq
from slicecone import cone_test, embedding_test

def ang(u, w):
    return np.arctan2(np.linalg.norm(np.cross(u, w)), np.dot(u, w))

a, b, c, d = map(np.array, ([0., 0, 0], [3., 0, 0], [3., 3, 0], [0., 3, 0]))
s = 1.0
def omega_v1(h):
    v1, v2 = np.array([1.5, s, h]), np.array([1.5, 3 - s, h])
    return 2*np.pi - (ang(a-v1, b-v1) + ang(b-v1, v2-v1) + ang(v2-v1, a-v1))
h = brentq(lambda h: omega_v1(h) - np.pi/2, 0.05, 50)
v1, v2 = np.array([1.5, s, h]), np.array([1.5, 3 - s, h])
print('ridge height h=%.6f, omega(v1)=omega(v2)=%.6f (pi/2=%.6f)' % (h, omega_v1(h), np.pi/2))

def run(t, w=0.3, shift=0.0):
    bp, cp = np.array([3, 1.5 - w + shift, 0.]), np.array([3, 1.5 + w + shift, 0.])
    x = np.array([3 - 1.5*t, 1.5 + shift, t*h])
    C = [a, b, bp, x, cp, c, d]
    al = [ang(b-a, v1-a) + ang(v1-a, d-a),        # a: triangle abv1 + back slope
          ang(a-b, v1-b) + ang(v1-b, c-b),        # b
          ang(b-bp, x-bp),                        # b'
          2*np.pi - ang(bp-x, cp-x),              # x (loop point)
          ang(x-cp, c-cp),                        # c'
          ang(b-c, v2-c) + ang(v2-c, d-c),        # c
          ang(c-d, v2-d) + ang(v2-d, a-d)]        # d
    L = [np.linalg.norm(C[(i+1) % 7] - C[i]) for i in range(7)]
    r = cone_test(np.array(L), np.array(al))
    e = embedding_test(np.array(L), np.array(al))
    return r, e

for t in (0.1, 0.3, 0.5, 0.7, 0.9):
    r, e = run(t)
    print('spike t=%.1f: tau=%.4f (cone angle), visible=%s, margin=%+.4f, winding_ok=%s, embedding=%s' %
          (t, r['tau'], r['visible'], r['margin'], r['winding_ok'], e))
print('shifted spike (paper: lives but visibility blocked):')
for t in (0.3, 0.5):
    r, e = run(t, w=0.2, shift=0.9)
    print('  t=%.1f shift=0.9: visible=%s margin=%+.4f embedding=%s' % (t, r['visible'], r['margin'], e))

print('spike crossing the ridge into the back slope (as in paper Fig.7, x beyond the merged apex):')
def run2(u, w=0.3, rw=0.15):
    bp, cp = np.array([3, 1.5 - w, 0.]), np.array([3, 1.5 + w, 0.])
    r1, r2 = np.array([1.5, 1.5 - rw, h]), np.array([1.5, 1.5 + rw, h])
    x = np.array([1.5 - 1.5*u, 1.5, (1 - u)*h])     # on the back slope (plane through ad and ridge)
    C = [a, b, bp, r1, x, r2, cp, c, d]
    al = [ang(b-a, v1-a) + ang(v1-a, d-a),
          ang(a-b, v1-b) + ang(v1-b, c-b),
          ang(b-bp, r1-bp),
          ang(bp-r1, v1-r1) + ang(v1-r1, x-r1),
          2*np.pi - ang(r1-x, r2-x),
          ang(x-r2, v2-r2) + ang(v2-r2, cp-r2),
          ang(r2-cp, c-cp),
          ang(b-c, v2-c) + ang(v2-c, d-c),
          ang(c-d, v2-d) + ang(v2-d, a-d)]
    L = [np.linalg.norm(C[(i+1) % 9] - C[i]) for i in range(9)]
    return cone_test(np.array(L), np.array(al)), embedding_test(np.array(L), np.array(al))
for u in (0.05, 0.2, 0.4, 0.6, 0.8):
    r, e = run2(u)
    print('  back-slope depth u=%.2f: visible=%s margin=%+.4f winding_ok=%s embedding=%s' % (u, r['visible'], r['margin'], r['winding_ok'], e))
