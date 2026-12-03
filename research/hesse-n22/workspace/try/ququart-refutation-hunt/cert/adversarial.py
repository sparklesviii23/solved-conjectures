"""Independent floating-point adversarial separation. Requires NumPy."""

import argparse
from fractions import Fraction
import itertools
import json
from pathlib import Path

import numpy as np

from binary_exact import scores as exact_binary_scores
from rationalize_primal import rational_chart


PAIRS = tuple(itertools.combinations(range(4), 2))


def haar(rng, count):
    shape = (count, 4, 4)
    q, r = np.linalg.qr(rng.normal(size=shape) + 1j * rng.normal(size=shape))
    diagonal = np.diagonal(r, axis1=1, axis2=2)
    return q * (diagonal / np.abs(diagonal))[:, None, :]


def evaluate(W, bases, labels=None):
    values = np.einsum("bip,nij,bjp->bnp", bases.conj(), W, bases).real
    if labels is None:
        labels = values.argmax(axis=1)
    return np.take_along_axis(values, labels[:, None, :], axis=1).sum(axis=(1, 2)), labels


def jacobi(W, bases, sweeps, rng, labels=None):
    """Maximize over each two-column unitary exactly for the current labels."""
    adaptive = labels is None
    if adaptive:
        _, labels = evaluate(W, bases)
    for _ in range(sweeps):
        for pair_index in rng.permutation(len(PAIRS)):
            p, q = PAIRS[pair_index]
            difference = W[labels[:, p]] - W[labels[:, q]]
            span = bases[:, :, [p, q]]
            compression = np.einsum("bia,bij,bjc->bac", span.conj(), difference, span)
            _, vectors = np.linalg.eigh(compression)
            bases[:, :, [p, q]] = span @ vectors[:, :, ::-1]
        if adaptive:
            _, labels = evaluate(W, bases)
    return evaluate(W, bases, labels)


def two_label_max(W):
    best = -np.inf
    strategy = None
    spectra = []
    for a, b in itertools.combinations_with_replacement(range(len(W)), 2):
        eig, basis = np.linalg.eigh(W[a] - W[b])
        spectra.append((a,b,[str(x) for x in eig]))
        offset = np.trace(W[b]).real
        for k in range(5):
            value = offset + eig[4 - k:].sum()
            if value > best:
                best = float(value)
                strategy = ((b,) * (4 - k) + (a,) * k, basis)
    return best, strategy, spectra


def audit(W, seed=20261130, restarts=1024, pattern_restarts=4, sweeps=24, hops=8, binary_fixture=False):
    if W.ndim != 3 or W.shape[1:] != (4, 4) or len(W) < 1:
        raise ValueError("W must have shape (n, 4, 4)")
    if not np.all(np.isfinite(W)) or not np.allclose(W, W.conj().transpose(0, 2, 1), atol=1e-12, rtol=0):
        raise ValueError("W must be finite and Hermitian")
    rng = np.random.default_rng(seed)
    W = (W+W.conj().transpose(0,2,1))/2
    binary, (labels, basis), spectra = two_label_max(W)
    exact_witness = [[[ [str(Fraction(float(v.real))),str(Fraction(float(v.imag)))]
                        for v in row] for row in A] for A in W]
    binary_lower, binary_upper = exact_binary_scores(exact_witness, spectra)
    best = (binary, np.asarray(labels), basis, "two-label eigenvalues")
    adaptive = haar(rng, restarts)
    values, labels = jacobi(W, adaptive, sweeps, rng)

    def take_best(best, scores, labels, bases, stage):
        i = scores.argmax()
        if scores[i] > best[0]:
            return float(scores[i]), labels[i].copy(), bases[i].copy(), stage
        return best

    best = take_best(best, values, labels, adaptive, "adaptive restarts")
    elite = np.argsort(values)[-min(64, len(values)):]
    elite_bases = adaptive[elite].copy()
    elite_scores = values[elite].copy()
    for hop in range(hops):
        strength = 0.12 + (hop % 5) * 0.12
        trials, _ = np.linalg.qr(elite_bases + strength * haar(rng, len(elite)))
        scores, labels = jacobi(W, trials, sweeps, rng)
        best = take_best(best, scores, labels, trials, "basin hopping")
        improved = scores > elite_scores
        elite_bases[improved] = trials[improved]
        elite_scores[improved] = scores[improved]

    patterns = [
        pat for pat in itertools.combinations_with_replacement(range(len(W)), 4)
        if len(set(pat)) in (3, 4)
    ]
    pattern_counts = {k: sum(len(set(pat)) == k for pat in patterns) for k in (3, 4)}
    for start in range(0, len(patterns), 128):
        labels = np.repeat(np.array(patterns[start:start + 128]), pattern_restarts, axis=0)
        bases = haar(rng, len(labels))
        scores, _ = jacobi(W, bases, sweeps, rng, labels)
        best = take_best(best, scores, labels, bases, "fixed multiset Jacobi sweeps")
    report = {
        "score": best[0],
        "labels": best[1],
        "basis": best[2],
        "best_stage": best[3],
        "two_label_score": binary,
        "two_label_exact_rational_bracket": [str(binary_lower),str(binary_upper)],
        "adaptive_restarts": restarts,
        "basin_hopping_trials": hops * len(elite),
        "fixed_pattern_counts": pattern_counts,
        "fixed_restarts_per_pattern": pattern_restarts,
        "jacobi_sweeps": sweeps,
        "seed": seed,
    }
    if binary_fixture:
        report["binary_fixture"] = {"witness": exact_witness, "spectra": spectra,
                                    "bracket":[str(binary_lower),str(binary_upper)]}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("witness_file", type=Path)
    parser.add_argument("--restarts", type=int, default=1024)
    parser.add_argument("--pattern-restarts", type=int, default=4)
    parser.add_argument("--sweeps", type=int, default=24)
    parser.add_argument("--hops", type=int, default=8)
    parser.add_argument("--seed", type=int, default=20261130)
    parser.add_argument("--basis-out", type=Path)
    parser.add_argument("--binary-fixture-out", type=Path)
    args = parser.parse_args()
    if min(args.restarts, args.pattern_restarts, args.sweeps) < 1 or args.hops < 0:
        parser.error("restart and sweep counts must be positive, hopping count nonnegative")
    with np.load(args.witness_file, allow_pickle=False) as data:
        results = audit(data["W"], args.seed, args.restarts, args.pattern_restarts, args.sweeps,
                        args.hops, args.binary_fixture_out is not None)
        results["input"] = args.witness_file.name
        cap_key = "cap" if "cap" in data else "detected_support"
        if cap_key in data:
            results["tested_cap"] = float(data[cap_key].item())
            results["score_minus_cap"] = results["score"] - results["tested_cap"]
        if "white_noise_offset" in data:
            results["white_noise_offset"] = float(data["white_noise_offset"].item())
            results["detected_visibility"] = results["score"] - results["white_noise_offset"]
        elif "cap" in data and "visibility" in data:
            results["restricted_primal"] = float(data["visibility"].item())
            results["detected_visibility"] = results["restricted_primal"] + results["score_minus_cap"]
    if args.binary_fixture_out is not None:
        proof = results.pop("binary_fixture")
        if results.get("score_minus_cap", 0) > 1e-9:
            denominator = 10**12
            proof["violation"] = {
                "cap": str(Fraction(results["tested_cap"])),
                "labels": results["labels"].tolist(),
                "chart": rational_chart(results["basis"], denominator),
                "denominator": denominator,
            }
        args.binary_fixture_out.write_text(json.dumps(proof))
    basis = results.pop("basis")
    labels = results.pop("labels")
    if args.basis_out is not None:
        np.savez(args.basis_out, basis=basis, labels=labels)
    results["labels"] = [int(label) for label in labels]
    results["rigorous"] = False
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
