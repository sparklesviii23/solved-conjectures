# Pivot-conditioned G1 certificate test

**The tested 40-variable certificate family missed 1/12 even on its finite constraint set.** Combining the different choices of pivot on each triple improved the objective. Both displays are LP objectives for a majorizing kernel. They do not measure an actual frame’s visibility.

| Status | Constraints | Rows | Cost coefficient | Excess above 1/12 | 1−3τ |
|---|---|---:|---:|---:|---:|
| float | Each ordered pivot pair | 22,488 | 0.150194876 | +0.066861543 | 0.549415 |
| float | Sum over permutations of each label multiset | 6,018 | 0.145315689 | +0.061982356 | 0.564053 |

Each run used 48 frame/cost cases from the Phase 1 rerun. For each size the program selected two lowest-G1 eligible records and a record maximizing the geometric lower bound, then used both fitted G1 costs and isotropic costs. Labels can coincide in the two-point product measure. Both platforms agreed to eight decimals. The active dual mixtures use 12 and 9 positive weights. They reproduce the objectives to better than 1e−7. Each binary witness contains the constraint rows, costs, weights, case/label indices and primal multipliers. [Ordered witness](lp_witness.npz) · [Permutation-sum witness](permutation_sum_witness.npz) · [Solver log](run.log)

## Measure and constraints

For a fixed label k, exclude k and use masses cᵢ on the phase-fixed projections φᵢ. Write tᵢ=‖φᵢ‖². The mass m=3−cₖ follows from the trace of Parseval. The moment of t is 2, the moment of 1−t is 1−cₖ, and the moment of √(1−t)φ is zero. The moment of t(1−t) is the geometric defect at the pivot, hence at least the cut on eligible frames. Imposing mass 2 in addition to the stated first moments would force cₖ=1. The tetrahedron check in the Phase 1 verifier gives an exact example.

The LP draws k with probability cₖ/3, then draws i and j independently with probabilities cᵢ/m. The conditional loss is m²D G1/2. Integration gives the original Gurvits-weighted sum over unordered triples. G1 is evaluated with the exact two-dimensional eigenvalue formula in each candidate plane, with floating-point entries. Each row uses the actual PSD costs. Three estimators for the same total trace budget give two signed shifts. The other signed shifts use the radial and off-diagonal conservation laws. The cut is inserted as a nonnegative expected slack.

With sᵢ=tr Yᵢ, the PSD terms multiply disk harmonics by either √(sᵢsⱼ) or tr(√Yᵢ√Yⱼ). The radial powers are 1 and 2. The angular pairs (ℓ,m′) are (0,1), (1,0), (0,2), (1,1), (2,0), (2,2), (3,0). The normalized disk variable is z=⟨φᵢ,φⱼ⟩/√(tᵢtⱼ), and the disk polynomial uses Re(z^m′)Pℓ^(0,m′)(2|z|²−1). The radial factors remove zero-radius ambiguities. The global Bessel budget uses 2Σ cᵢsᵢ−‖Σ cᵢ√Yᵢ‖²_HS, expanded with the pivot terms restored.

For the low mode hᵢ=√(1−tᵢ)φᵢ, the q-weighted Gram annihilates √q, where qᵢ=cᵢ/m, and its operator norm is at most 1/m by Parseval. Projecting √(qᵢsᵢ) off √q pays for its positive contribution with Var_q(√s)/m. The code checks the moments, integrated sign conditions, trace normalization and dual objectives. A pointwise majorant would have to pass these physical rows. The positive excess supplies a numerical obstruction to this finite family, with no rational global certificate to extract.

**Next mathematical step.** Add a cost-dependent inequality that bounds the residual on the active pairs using the compressed two-dimensional cost matrices, retaining their relative eigendirections. The nine-row dual mixture gives a concrete test for whether a proposed inequality adds information. A global split would separately need the near-line coverage identified in Phase 1.

## Reproduce

Run after the Phase 1 sweep in the checkout root. On Quadrillion substitute python3 and set PYTHONPATH to the workspace deps directory.

~~~sh
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 try/qutrit-lock-atlas/.venv/bin/python try/qutrit-pivot-bochner-bessel-rerun/pivot.py
~~~
