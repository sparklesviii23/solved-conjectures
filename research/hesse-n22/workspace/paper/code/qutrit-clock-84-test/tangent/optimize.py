"""Diagnostic descent using the active primal/dual of the restricted clock LP."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import argparse
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "search"))
import adversarial as adv


def dagger(batch):
    return batch.swapaxes(-1, -2).conj()


def deform(center, params, pairs):
    rays = center.copy()
    for pair, param in zip(pairs, params):
        adv.pair_mix(rays, pair, param)
    return rays


def value_gradient(rays):
    projectors = adv.outer(rays)
    triples = adv.TRIPLES
    phases = np.array([1, adv.OMEGA**2, adv.OMEGA])
    contrast = (projectors[triples] * phases[None, :, None, None]).sum(axis=1)
    left, singular, right_star = np.linalg.svd(contrast)
    unitary = left @ right_star
    eig, basis = np.linalg.eig(unitary)
    value, witness, probs = adv.lp(projectors, basis)
    # First variation of the optimum on a smooth primal/dual branch.
    # For a moving basis B, its generator L=B* dB gives
    # d<B_j,W_a B_j>=2 Re sum_k conjugate(L_kj) (B* W_a B)_kj.
    weighted_w = np.einsum("bja,amn->bjmn", probs, witness)
    w_col = (weighted_w @ basis.transpose(0, 2, 1)[..., None])[..., 0]
    w_local = dagger(basis) @ w_col.transpose(0, 2, 1)
    separation = eig[:, None, :] - eig[:, :, None]
    diagonal = np.arange(3)
    separation[:, diagonal, diagonal] = 1
    coeff = eig[:, :, None] / separation
    coeff[:, diagonal, diagonal] = 0
    # The polar Sylvester equation in right singular coordinates.
    right = dagger(right_star)
    inp = np.eye(27, dtype=complex).reshape(27, 9, 3)
    inp = np.concatenate((inp, 1j*inp))
    dP = inp[..., :, None]*rays.conj()[None, :, None, :]
    dP = dP + dagger(dP)
    dC = np.einsum("pbjmn,j->pbmn", dP[:, triples], phases)
    local = dagger(left) @ dC @ right
    K = (local - dagger(local)) / (singular[:, :, None] + singular[:, None, :])
    transform = right_star @ basis
    L = (dagger(transform) @ K @ transform) * coeff
    grad_clock = 2 * np.einsum("pbkj,bkj->p", L.conj(), w_local).real
    grad_target = value/3 * np.einsum("pamn,anm->p", dP, witness).real
    slope = np.einsum("amn,anm->", witness, projectors/3-np.eye(3)/9).real
    return value, (grad_clock - grad_target)/slope


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("seed", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--iterations", type=int, default=150)
    parser.add_argument("--random", type=int, default=19)
    args = parser.parse_args()
    seed = json.loads(args.seed.read_text())
    frame = np.array(seed["rays"]) @ np.array([1, 1j])
    rng = np.random.default_rng(args.random)
    pairs = adv.PAIRS[rng.permutation(len(adv.PAIRS))]
    best = 1
    evaluations = 0

    def evaluate(params):
        nonlocal best, evaluations
        rays = deform(frame, params, pairs)
        value, grad = value_gradient(rays)
        # Only the explicit polynomial/rational motion of ray coordinates
        # is differenced. The LP is solved once for all gradient components.
        h = 1e-7
        steps = np.eye(len(params))*h
        jac = np.array([(deform(frame, params+step, pairs) -
                         deform(frame, params-step, pairs)).ravel()/(2*h) for step in steps])
        g = np.c_[jac.real, jac.imag] @ grad
        evaluations += 1
        if value < best-1e-10:
            best = value
            print(evaluations, value, flush=True)
            args.output.write_text(json.dumps({"clock": value, "rays": adv.complex_data(rays)}))
        return value, g

    initial = np.zeros(len(pairs))
    res = minimize(evaluate, initial, jac=True, method="L-BFGS-B",
                   options={"maxiter": args.iterations, "maxls": 15, "ftol": 2e-12})
    print(res.message, "iterations", res.nit, "evaluations", res.nfev, flush=True)


if __name__ == "__main__":
    main()
