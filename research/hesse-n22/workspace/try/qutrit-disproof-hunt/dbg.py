import numpy as np, clarabel
from scipy import sparse
from full_sdp import *
S=FullSDP(9); E=povm_from_rows(hesse_rows()); print(S.solve(E), S.last_status, abs(E.sum(0)-np.eye(3)).max())
rng=np.random.default_rng(1)
for eps in (1e-6,1e-4,1e-2):
    E2=povm_from_rows(hesse_rows()+eps*(rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)))); print(eps,S.solve(E2),S.last_status)
