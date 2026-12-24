"""Sanity check of the engine against the known failure: L = T(H4) ⊓ O(H4) (trivial and op brace on
Sweedler's H4 = H4*) is not a brace.  Generic comodules: two unrelated H4-coactions on one space."""
import numpy as np, itertools
from c_engine import Brace, Pair, LComod, defect_search
from c_braces_h4 import MD as MD4, DEL as DEL4, ANT
n = 4
MD = [[{k: c for k, c in enumerate(MD4[i][j]) if c} for j in range(n)] for i in range(n)]
MO = [[MD[j][i] for j in range(n)] for i in range(n)]
S = [{k: c for k, c in enumerate(ANT[j]) if c} for j in range(n)]
T = Brace(n, MD, MD, DEL4, S, ['1', 'g', 'x', 'gx'])
O = Brace(n, MD, MO, DEL4, S, ['1', 'g', 'x', 'gx'])
print('T check', T.check(), 'O check', O.check())
L = Pair(T, O)
Cx = T.regular(T.subcomodule(2))
Pm = np.array([[1, 1], [1, 2]], dtype=object); Pi = np.array([[2, -1], [-1, 1]], dtype=object)
conj = [Pm.dot(m).dot(Pi) for m in Cx]
G = LComod(L, Cx, conj)
w, D, kd = defect_search(G, G, G)
print('generic slots: word', w, 'krylov', kd, 'nonzero entries', None if D is None else int((D != 0).sum()))
