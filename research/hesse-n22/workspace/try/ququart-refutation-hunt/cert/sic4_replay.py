"""Weyl–Heisenberg reduced numerical LP for the ququart SIC calibration."""

import argparse
import itertools
import json

import numpy as np
from scipy.optimize import linprog

from adversarial import haar, jacobi


def sic():
    z = np.exp(1j * np.pi / 4)
    phi = (1 + np.sqrt(5)) / 2
    f = np.array([np.sqrt(2), z*(1-z)*(phi**1.5+z.conj()),
                  1j*(2-np.sqrt(2)), z*(1-z)*(phi**1.5-z.conj())])
    f /= np.linalg.norm(f)
    X = np.roll(np.eye(4), 1, axis=0)
    Z = np.diag(1j**np.arange(4))
    D = np.array([np.linalg.matrix_power(X,x) @ np.linalg.matrix_power(Z,z)
                  for x, z in itertools.product(range(4), repeat=2)])
    # Search the displacement translate of the standard order-three Clifford.
    J = np.arange(4)
    F = (1j) ** (J[:, None] * J[None, :]) / 2
    S = np.diag(np.exp(1j * np.pi * J**2 / 4))
    rotations = [np.eye(4, dtype=complex)]
    keys = set()
    for V in rotations:
        for generator in (F, S, X, Z):
            B = V @ generator
            pivot = B.flat[np.flatnonzero(abs(B).ravel() > 1e-10)[0]]
            B *= pivot.conj()/abs(pivot)
            key = tuple(np.round(B.ravel(), 10))
            if key not in keys:
                keys.add(key)
                rotations.append(B)
    rotations = np.array([V for V in rotations
                          if abs(np.trace(V @ V @ V))/4 > 1-1e-12
                          and abs(np.trace(V))/4 < 1-1e-12])
    U = rotations[np.argmax(abs(np.einsum("i,aij,j->a", f.conj(), rotations, f)))]
    assert abs(np.vdot(f, U @ f)) > 1 - 1e-12
    assert abs(np.trace(U @ U @ U))/4 > 1 - 1e-12
    assert np.max(abs(abs(np.einsum("i,aij,j->a", f.conj(), D, f)[1:])**2-0.2)) < 1e-12
    return D, f, U


def generate(seed, iterations):
    D, f, U = sic()
    I = np.eye(4)
    P = np.outer(f, f.conj())
    group = np.array([I, U, U @ U])
    rng = np.random.default_rng(seed)

    def twirl(B):
        return sum(V @ B @ V.conj().T for V in group) / 3

    row, col = np.triu_indices(4, 1)

    def coordinates(B):
        diagonal = np.diagonal(B, axis1=-2, axis2=-1).real[..., :3]
        upper = B[..., row, col]
        return np.concatenate([diagonal, upper.real, upper.imag], axis=-1)

    direction = coordinates(4*P-I)
    identity = coordinates(I)

    def columns(bases, labels):
        compressed = np.einsum("bkij,bkj->bki", D[labels].conj().transpose(0,1,3,2),
                               bases.transpose(0,2,1))
        return coordinates(twirl(np.einsum("bki,bkj->bij", compressed, compressed.conj())))

    bases = haar(rng, 3000)
    label_pool = np.vstack([np.zeros(4, dtype=int), rng.integers(16, size=(len(bases), 4))])
    basis_pool = np.concatenate([I[None], bases])
    X = columns(basis_pool, label_pool)
    all_patterns = np.array([(0,) + p for p in itertools.combinations_with_replacement(range(16), 3)
                             if len(set((0,) + p)) >= 2])
    for i in range(iterations):
        constraints = np.vstack([np.column_stack([X.T, -direction]), np.r_[np.ones(len(X)), 0]])
        lp = linprog(np.r_[np.zeros(len(X)), -1.], A_eq=constraints, b_eq=np.r_[identity, 1.],
                     bounds=(0, None), method="highs")
        assert lp.success, lp.message
        dual = lp.eqlin.marginals[:15]
        Y = np.diag(np.r_[dual[:3], 0]).astype(complex)
        Y[row, col] = (dual[3:9] + 1j * dual[9:15]) / 2
        Y[col, row] = Y[row, col].conj()
        Y = twirl(Y)
        W = D @ Y @ D.conj().transpose(0,2,1)
        adaptive = haar(rng, 300)
        values, labels = jacobi(W, adaptive, 36, rng)
        X_ad = columns(adaptive, labels)
        fixed = haar(rng, len(all_patterns))
        values_fixed, _ = jacobi(W, fixed, 36, rng, all_patterns)
        X_fixed = columns(fixed, all_patterns)
        score = max(values.max(), values_fixed.max())
        low = lp.x[-1]
        adjusted = score - np.trace(Y).real
        print(json.dumps({"iteration": i+1, "restricted_primal": low,
                          "detected_support_minus_white": adjusted,
                          "gap": adjusted-low}), flush=True)
        if adjusted - low < 1e-8:
            break
        select = np.flatnonzero(values > score - max(0.02, (adjusted-low)*1.5))
        fixed_select = np.argsort(values_fixed)[-60:]
        X = np.concatenate([X, X_ad[select], X_fixed[fixed_select]])
        basis_pool = np.concatenate([basis_pool, adaptive[select], fixed[fixed_select]])
        label_pool = np.concatenate([label_pool, labels[select], all_patterns[fixed_select]])
    support = np.flatnonzero(lp.x[:-1] > 1e-12)
    unitary = basis_pool[support]
    label = label_pool[support]
    weights = lp.x[support] / len(group)
    expanded_bases = []
    expanded_labels = []
    for V in group:
        new_D = V @ D @ V.conj().T
        comparison = abs(np.einsum("aij,bij->ab", new_D, D.conj())) / 4
        perm = comparison.argmax(axis=1)
        assert comparison[np.arange(16), perm].min() > 1 - 1e-12
        expanded_bases.extend(V @ unitary)
        expanded_labels.extend(perm[label])
    return W, low, score, expanded_bases, expanded_labels, np.tile(weights, len(group))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=4364)
    parser.add_argument("--iterations", type=int, default=32)
    parser.add_argument("--witness-out")
    args = parser.parse_args()
    witness, value, cap, basis, labels, weights = generate(args.seed, args.iterations)
    if args.witness_out:
        np.savez(args.witness_out, W=witness, cap=cap, restricted_primal=value,
                 bases=np.array(basis), labels=np.array(labels), weights=weights)
