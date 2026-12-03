"""Shared floating-point helpers: fixed-law visibility under prod D_T^alpha (alpha may be inf)."""
import sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/"qutrit-partition-lemma"/"search"))
from partition_sdp import PartitionSDP, TRIPLES, PARTITIONS, INCIDENCE, projectors
T3 = (1 + 4*np.cos(np.pi/9))/6
_S = None
def masses(R, alpha):
    D = abs(np.linalg.det(R[TRIPLES]))**2
    prod = np.prod(D[PARTITIONS], axis=1)
    if np.isinf(alpha):
        w = (prod >= prod.max()*(1-1e-9)).astype(float)
    else:
        w = (prod/prod.max())**alpha
    return INCIDENCE @ (w/w.sum())
def value(R, alpha=2.0, details=False):
    global _S
    if _S is None: _S = PartitionSDP()
    try:
        r = _S._solve(projectors(np.asarray(R)), masses(R, alpha), details)
    except Exception:
        return None if details else np.nan
    if details: return r
    return float(r["v"]) if isinstance(r, dict) else float(r)
def retract(R, it=4000):
    R = R/np.linalg.norm(R, axis=1, keepdims=True)
    for _ in range(it):
        w, V = np.linalg.eigh((R.T @ R.conj())/3)
        if w[0] < 1e-9: return None
        R = R @ ((V*w**-.5) @ V.conj().T).T
        nr = np.linalg.norm(R, axis=1, keepdims=True); R = R/nr
        if abs(nr-1).max() < 1e-12: return R
    return R if abs(nr-1).max() < 1e-8 else None
W = np.exp(2j*np.pi/3)
def sic(t=0.0):
    f = np.array([0, 1, -np.exp(1j*t)])/np.sqrt(2); X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
