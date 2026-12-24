"""Control: is L = H ⊓ H itself a brace for H = H4 # kZ2?  4-dim generic slot representations.
Copy 1 acts through comod(0,0) ⊕ comod(0,1) (h acts non-trivially), copy 2 through a generic
conjugate of comod(1,0) ⊕ comod(0,1).  (reform.md, Section 5.)"""
import sys, itertools
import numpy as np
from brace_engine import Model, Triple
from ef_brace import H, comod

Mo = Model(H)
def dsum(r1, r2):
    out = []
    for m1, m2 in zip(r1, r2):
        z = np.zeros((m1.shape[0] + m2.shape[0],) * 2, dtype=object); z[...] = 0
        z[:m1.shape[0], :m1.shape[0]] = m1; z[m1.shape[0]:, m1.shape[0]:] = m2
        out.append(z)
    return out
U = np.array([[1, 1, 1, 0], [0, 1, 1, 1], [0, 0, 1, 1], [0, 0, 0, 1]]); Lw = np.array([[1, 0, 0, 0], [1, 1, 0, 0], [0, 1, 1, 0], [1, 0, 1, 1]])
P = np.array(U @ Lw, dtype=object)   # unimodular
Pi = np.array(np.round(np.linalg.inv(np.array(P, dtype=float))).astype(int), dtype=object)
assert (P.dot(Pi) == np.eye(4, dtype=int)).all()
conj = lambda r: [Pi.dot(m).dot(P) for m in r]
r1 = dsum(Mo.comodule_rep(comod(0, 0)), Mo.comodule_rep(comod(0, 1)))
r2 = conj(dsum(Mo.comodule_rep(comod(1, 0)), Mo.comodule_rep(comod(0, 1))))
G = Mo.generic(r1, r2)
tr = Triple(Mo, G, G, G)
mixed = [(w1, w2) for w1 in Mo.letters for w2 in Mo.letters if w1[0] != w2[0]]
hits = 0
for w in mixed:
    d = tr.defect(w)
    if np.any(d):
        hits += 1
        if hits <= 3:
            print('NONZERO at', w, 'nnz', int(np.count_nonzero(d)), 'max', int(np.abs(d).max()), flush=True)
print('mixed length-2 words with nonzero defect:', hits, 'of', len(mixed))
