"""Sanity: generic L-comodules (two unrelated B8-coactions on one space) do show a defect in B8 ⊓ B8,
so the engine detects defects; uniform slots from one brace sub-object show none."""
import numpy as np, itertools
from c_engine import LComod, tens, diag, dot, circ, defect_search
from c_b8 import b8
B = b8()
Cx = B.regular(B.subcomodule(B.names.index('x')))
Chx = B.regular(B.subcomodule(B.names.index('hx')))
Pm = np.array([[1, 1], [1, 2]], dtype=object); Pi = np.array([[2, -1], [-1, 1]], dtype=object)
conj = [Pm.dot(m).dot(Pi) for m in Cx]
G = LComod(B, Cx, conj)          # generic: copy 2 coaction is a conjugate of copy 1
G2 = LComod(B, Cx, Chx)
for nm, V in [('gen', G), ('gen2', G2)]:
    for slots in itertools.product([V, diag(B, Cx)], repeat=3):
        w, D, kd = defect_search(*slots)
        print(nm, [s.d for s in slots], 'defect word' if w else 'zero', w, 'krylov', kd)
