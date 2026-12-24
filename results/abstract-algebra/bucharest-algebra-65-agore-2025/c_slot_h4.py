"""Which slot-1 comodules are left-good (D(a, L, L) = 0) in L = T(H4) ⊓ O(H4)?"""
import numpy as np, itertools
from c_engine import LComod, defect_search, tens
from c_sanity_h4 import T, O, L, Cx, conj
triv = T.trivial()
G = LComod(L, Cx, conj)
I1 = tens(L, Cx, triv)     # coefficients in i1(T)
I2 = tens(L, triv, Cx)     # coefficients in i2(O)
TT = tens(L, Cx, Cx)
for nm, V in [('i1', I1), ('i2', I2), ('tens', TT), ('gen', G)]:
    for nm2, (V2, V3) in [('gen,gen', (G, G)), ('i1,i2', (I1, I2)), ('i2,i1', (I2, I1)), ('gen,i1', (G, I1)), ('i2,gen', (I2, G))]:
        w, D, kd = defect_search(V, V2, V3)
        print(nm, '|', nm2, '->', 'DEFECT' if w else 'zero', w, kd)
