import numpy as np
from slicecone import Poly, analyse_slice
from faceside import margin_face
rng = np.random.default_rng(5); err = 0; c = 0
for t in range(300):
    X = rng.normal(size=(rng.integers(5, 15), 3))
    P = Poly(X); a = analyse_slice(P, np.array([0, 0, 1.]), 0.0)
    if a is None: continue
    up = X[X[:, 2] > 0]
    r = margin_face(a['sl']['pts'][:, :2], up)
    if r is None: continue
    c += 1
    err = max(err, abs(r[0]['margin'] - a[+1]['margin']), abs(r[0]['tau'] - a[+1]['tau']))
print('face-side vs slice formulation on %d slices: max diff %.2e' % (c, err))
