"""Least energy of the three unit rotations over all director gradients, for a random positive-definite isotropic material."""
import numpy as np
def material_energy(seed=0, n=3, m=3):
    rng = np.random.default_rng(seed); T, S, K = [g@g.T/4 + .3*np.eye(m+1) for g in rng.normal(size=(3, m+1, m+1))]; K[0, :] = K[:, 0] = 0
    d = np.eye(n); tr = np.einsum('aA,bB->aAbB', d, d)/n; i1 = np.einsum('ab,AB->aAbB', d, d); i2 = np.einsum('aB,bA->aAbB', d, d)
    C = np.einsum('sr,x->srx', T, tr.ravel()) + np.einsum('sr,x->srx', S, ((i1+i2)/2-tr).ravel()) + np.einsum('sr,x->srx', K, ((i1-i2)/2).ravel())
    C = C.reshape(m+1, m+1, n, n, n, n); eps = np.zeros((3, 3, 3))
    for i, j, k, s in ((0,1,2,1),(1,2,0,1),(2,0,1,1),(0,2,1,-1),(2,1,0,-1),(1,0,2,-1)): eps[i, j, k] = s
    Q = sum(np.einsum('ai,sraAbB,bj->siArjB', g, C, g) for g in eps).reshape((m+1)*n*n, -1)
    Q = Q[:9, :9] - Q[:9, 9:]@np.linalg.solve(Q[9:, 9:], Q[9:, :9]); meff = .5/np.linalg.inv(S)[0, 0]
    return (lambda M: .5*M.ravel()@Q@M.ravel()), meff
