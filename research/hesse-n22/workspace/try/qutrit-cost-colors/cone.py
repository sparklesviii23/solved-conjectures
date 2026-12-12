"""Numerical separation oracle for the distinct triple moment test."""

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import clarabel as cl
import itertools, sys

I = np.eye(3, dtype=complex)
H = [np.diag([1, -1, 0]), np.diag([1, 1, -2])]
for i, j in [(0, 1), (1, 2), (0, 2)]:
    A = np.outer(I[i], I[j])
    H.extend([A + A.T, 1j * (A - A.T)])
sigma = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def adj(x):
    return x.conj().swapaxes(-2, -1)


def psd(M):
    a, b = np.tril_indices(6)
    return (
        np.block([[M.real, -M.imag], [M.imag, M.real]])[:, a, b]
        * np.where(a == b, 1, np.sqrt(2))
    ).T


def make(r, alpha=1 / 12, binary=True, slack=False, bounds=None):
    # sum s_i=1, variables are three sets of 4 Bloch coefficients, Z traceless and two shifts
    v = np.linalg.svd(r[:, None, :].conj(), full_matrices=True)[2]
    V = adj(v)[:, :, 1:]
    basis = V[:, None] @ sigma @ adj(V)[:, None] / 2
    Y = np.zeros((3, 22, 3, 3), complex)
    T = np.eye(22)[0:12:4]
    for i in range(3):
        Y[i, i * 4 : i * 4 + 4] = basis[i]
    E = Y - alpha * T[:, :, None, None] * I
    E[:, 12:20] += H
    E[0, 20] = E[1, 21] = I
    E[2, 20:] = -I
    mats = [psd(e) for e in E]
    if binary:
        for i, j in itertools.permutations(range(3), 2):
            mats.append(
                psd(
                    Y[j]
                    - Y[i]
                    + ((1 - 2 * alpha) * T[i] - alpha * T[j])[:, None, None] * I
                )
            )
    blocks = np.vstack([T.sum(0), np.eye(22)[:12], *mats])
    cones = (
        [cl.ZeroConeT(1)]
        + [cl.SecondOrderConeT(4)] * 3
        + [cl.PSDTriangleConeT(6)] * len(mats)
    )
    b = np.zeros(len(blocks))
    b[0] = -1
    opts = cl.DefaultSettings()
    opts.verbose = False
    opts.max_threads = 1
    opts.chordal_decomposition_enable = False
    if slack:
        # Pay for relaxing every matrix constraint by delta I.
        blocks = np.column_stack(
            (blocks, np.r_[np.zeros(13), np.tile(psd(I[None])[:, 0], len(mats))])
        )
        blocks = np.vstack((blocks, np.eye(23)[-1]))
        b = np.r_[b, 0.0]
        cones.append(cl.NonnegativeConeT(1))
    if bounds is not None:
        rows=[]
        for i,j in itertools.permutations(range(3),2):
            lo,hi=bounds[i][0],bounds[j][1]
            rows.append(hi*T[i]-lo*T[j])
        blocks=np.vstack([blocks,rows]);b=np.r_[b,np.zeros(6)]
        cones.append(cl.NonnegativeConeT(6))
    m = blocks.shape[1]
    solver = cl.DefaultSolver(
        sparse.csc_matrix((m, m)),
        np.zeros(m),
        sparse.csc_matrix(-blocks),
        b,
        cones,
        opts,
    )
    return solver, basis
