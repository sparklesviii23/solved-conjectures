import sys, numpy as np
sys.path.insert(0, "../qutrit-disproof-hunt")
from full_sdp import FullSDP
from leakage_ansatz import ansatz_value
Y = np.load("leakage_low_frame.npy"); E = Y[:, :, None]*Y[:, None, :].conj()
print("sum E - I:", abs(E.sum(0)-np.eye(3)).max())
n = np.linalg.norm(Y, axis=1); print("polar-triple leakage ansatz:", ansatz_value(Y/n[:, None]))
print("unrestricted threshold v*(E) of this weighted POVM:", FullSDP(9).solve(E))
