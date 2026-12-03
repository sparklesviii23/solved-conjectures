# Directional pivot LP for qutrit Core-4 and G1

**Float result.** The flagged Core-4 gate passed at τ = 0.077525514. The unrestricted 48-case benchmark already exceeded 1/12. After 20 RTX PRO 6000 rounds the permutation-summed masters reached **0.139192199 for global Core-4** and **0.138584358 for cost-cut G1**. The target is 0.083333333, or visibility 0.75. Here v = 1 − 3τ is the visibility corresponding to the finite LP objective. A physical measurement on a particular frame requires integrating its loss over all triples.

**Exact result for the stored coefficients.** Treating the saved binary64 entries as rational numbers, inclusion-minimal obstructions to 1/12 exist on 16 summed Core-4 rows and 17 summed G1 rows. Every one-row deletion has an explicit feasible primal below 1/12. The physical inputs, evaluation of their features, and G1 membership remain floating point. The experiment leaves the conjecture open.

## Flag ⊕ qubit gate

**Float.** For n = 5 (flagged tetrahedron) and n = 4 (flagged trine), Clarabel fitted worst costs for each rule separately. The input constructor projects boundary costs back onto the positive cone and normalizes S = Σ cᵢ tr Yᵢ to one. Each Core-4 gate includes both cost choices for its frame. These are the objectives with the explicit flag theorem column disabled.

| Float gate | Ordered τ | Permutation-summed τ |
|---|---:|---:|
| Flagged tetrahedron | 0.077525512 | 0.077525513 |
| Flagged trine | 0.059073015 | 0.059073011 |
| Joint, on RTX | 0.077525514 | 0.077525513 |

**Exact / float scope.** The archived standalone reducible Core-4 checker passed 40 exact checks and rejected five mutations. The new family includes an optional column using that theorem's flag mixture bound on a supplied flag decomposition. Enabling it gave joint RTX τ = 0.077525514 ordered and 0.077525513 summed. The disabled-column test independently checks directional recovery on the named numerical examples. Theorem 1 concerns Core-4. On the flagged tetrahedron the fitted G1 cost gives physical G1 loss 0.084040821 (float), and the flag axis excludes this example from the G1 cost cut.

## Benchmarks and stress test

| Float master | Initial τ | Initial v | RTX round 20 τ | RTX round 20 v | CPU round 10 τ | CPU round 10 v |
|---|---:|---:|---:|---:|---:|---:|
| Archived direction-blind G1, geometric cut, summed | 0.145315689 | 0.564053 | — | — | — | — |
| Core-4, unrestricted, ordered | 0.121985918 | 0.634042 | 0.151452447 | 0.545643 | 0.143681820 | 0.568955 |
| Core-4, unrestricted, summed | 0.109176765 | 0.672470 | 0.139192199 | 0.582423 | 0.128650229 | 0.614049 |
| G1, cost cut, ordered | 0.124395020 | 0.626815 | 0.155986897 | 0.532039 | 0.154605727 | 0.536183 |
| G1, cost cut, summed | 0.102036872 | 0.693889 | 0.138584358 | 0.584247 | 0.135375496 | 0.593874 |

**Float pool and cut.** Core-4 used all 48 original frame/cost cases plus four flag/cost cases. For G1 the membership condition was the minimum over unit axes u of Σᵢ cᵢ |⟨u,rᵢ⟩|²⟨u,Yᵢu⟩ divided by S, with threshold 43253/4759518. A lower bound from the symmetric-tensor/partial-transpose relaxation accepted 13 of the 48. A specific axis below threshold excluded each of the other 35 and all four flag costs. Each case's numerical lower and upper values are in [membership.json](membership.json). On new CUDA proposals a cheaper sufficient test used the least eigenvalue on the symmetric tensor subspace with a 1e−7 margin. Eligible proposals can fail this sufficient test. Membership decisions have no interval or rational certification. The archived nine summed rows on their own admitted τ = 0 for Core-4, and zero of their rows had an eligible cost for G1. The archived geometric-cut benchmark therefore uses a different domain.

**Float search.** PyTorch 2.11.0+cu128 on an NVIDIA RTX PRO 6000 Blackwell Server Edition evaluated batches in float64/complex128. Each round drew 32 Gaussian QR frames at each of n = 4, 5, 6, 7, 8, 9, 10, 12, with two projected complex cost factors for every ray. At each size, four worst starts received three two-sided simultaneous-perturbation gradient steps in both frame and cost parameters. The 20 rounds covered 5,120 random proposals and 640 gradient endpoints, including endpoints that stayed at their start. The masters retained up to four worst violating rows per size, stage, and master, then refit with HiGHS dual simplex. CPU and CUDA draw different samples from their respective seeded generators.

**Float stopping condition.** The run reached the 20-round cap. Final sampled residuals against the entering multipliers were +0.0110940, −0.0006546, +0.0036591, and +0.0036716 in table order. Summed Core-4 stayed at 0.139192199 over rounds 19–20. The largest sampled violation across all four masters still exceeded 1e−5. All rounds and their objectives are in [RTX results](rtx20/results.json) and [CPU results](cpu-full/results.json).

## Directional constraints and normalization

**Exact fixture and algebra.** Write Qₖ = I − Pₖ, m = 3 − cₖ, sᵢ = tr Yᵢ, and aᵢⱼ = tr(YᵢPⱼ). Contact and Parseval give Σⱼ cⱼ aᵢⱼ = sᵢ and Σₖ cₖ Σᵢ≠ₖ cᵢ qᵢ|ₖ = S. The excluded-pivot plane total is **2S − Σᵢ cᵢ²sᵢ**. Including i = k restores 2S. Substituting p = s − q makes this corrected plane identity dependent on the trace and line totals. In the rational fixture S = 1/2 and the excluded plane sum is 3/4. The proposed same-index directional radial identity has residual −32/625 in that fixture. Drawing j independently and applying the centered moment to j gives exactly zero. The isolated checker rejected all three mutations. [Verifier](verify_identities.py)

**LP construction, evaluated in float.** Draw k with mass cₖ/3 and then draw i,j independently with masses cᵢ/m and cⱼ/m, excluding k and allowing i = j. With the phase fixed at k, write φᵢ = Qₖrᵢ up to that phase and tᵢ = ‖φᵢ‖². The free signed columns use equivalent budget estimators, row Parseval, and the zero means of tⱼ − 2/m and √(1−tⱼ)φⱼ. Weights pᵢ|ₖ, qᵢ|ₖ, aₖᵢ and √dᵢ attach to the independently drawn i. Contracting the vector mean against φᵢ gives a scalar shift. A same-index vector reweighting generally loses the cancellation. Repeated-label rows retain their probability and carry zero triple loss. Permutation summation groups each multiset with its actual distribution over available pivots.

**LP construction, evaluated in float.** For Bᵢ = QₖYᵢQₖ use det on the plane = |⟨rₖ,rᵢ⟩|²dᵢ to compute its rank-two square root. Angular pairs (ℓ,m′) = (0,1), (1,0), (0,2), (1,1), (2,0), (2,2), (3,0) use the normalized disk inner product and Jacobi polynomial with radial powers 1 and 2. Eight Gram factors retain scalar and matrix information through √p, √q, √aₖᵢ, compressed square roots, Bᵢ/√pᵢ, Bᵢ¹ᐟ²φᵢ, global square roots, and √s. The pair aₖᵢ is the contraction of Yₖ against the projected ray by contact. The two centered low-mode columns use the variance remaining after projection off the conditional √c direction. Global Bessel uses constant 2. Its projected counterpart applies the same contact bound to √Yᵢ Qₖ, whose squared Hilbert–Schmidt norm is pᵢ|ₖ. This differs from assuming a contact bound for √Bᵢ. The finite masters have 131 columns including τ and a rule-specific fixed-zero column. The full row definitions and loss branches are in [features.py](features.py).

## What binds

| RTX master | Exact support at stored optimum | Exact inclusion-minimal support above 1/12 | Float dominant case and labels (zero-based) | Float dual weight |
|---|---:|---:|---|---:|
| Core-4 ordered | 18 | 15 | r7n9gradientb1, (8,2,6) | 0.557630 |
| Core-4 summed | 17 | 16 | r7n9gradientb1, {2,6,8} | 0.590974 |
| G1 ordered | 22 | 16 | r6n10gradientb1, (5,2,7) | 0.292342 |
| G1 summed | 20 | 17 | r3n10gradientb2, {2,6,8} | 0.406205 |

**Exact meaning of minimal.** The first column counts the positive support of a dual attaining the restricted optimum with an invertible complementary basis. The second uses a separately pruned subset. Each pruned subset has an exact dual above 1/12 and a below-target primal for each single-row deletion. This establishes inclusion minimality within the selected rows. Absolute smallest cardinality over the entire search is undetermined. All coefficients in this check are the exact rationals represented by the stored binary floats. The standalone verifier reconstructs each dual and its objective by rational linear algebra, verifies the signs and reduced costs, and rejects mutations to loss, rank, dual sign and a deletion primal. [Exact GPU row data](rtx20/exact_rows.json) · [Verifier](verify_rows.py)

**Float geometry.** The dominant summed Core-4 triple lies in a nine-ray frame and has squared mutual overlaps 0.172876, 0.381311, 0.349143. Its dual objective contribution is 0.105763. The actual integrated Core-4 visibility of this frame/cost pair is 0.915567. The dominant summed G1 triple lies in a ten-ray frame with squared overlaps 0.223441, 0.492152, 0.236767 and actual integrated G1 visibility 0.889285. The historical Core-4 values 0.767423 (unrestricted) and 0.777339 (geometric cut) were the lowest observed in a previous search. Their status is empirical, and the latter uses the earlier frame cut. [Witness diagnostics](rtx20/analysis.json) · [Previous search](../qutrit-irreducible-g1-rerun/Result.md)

**Structural identity and next mathematical step.** For every fixed (k,i), the conditional second moment satisfies Σⱼ≠ₖ cⱼ φⱼφⱼ* = Qₖ by compression of Parseval. Hence m⟨φⱼ,Hᵢφⱼ⟩ − tr Hᵢ has zero conditional mean for any Hermitian Hᵢ supported on the pivot plane. Taking Hᵢ = Bᵢ, symmetrizing i,j, and then averaging pivots gives float dual sums −0.0908925 on the summed Core-4 witness and −0.1001359 on the summed G1 witness. Taking Hᵢ = Bᵢ²/pᵢ with the zero block defined by continuity yields −0.0915640 and −0.0999324. Both ordered witnesses also violate the identity. Adding either signed column individually and re-solving on each saved active support gives τ = 0 there (float). These dual mixtures lose the conditional alignment between a cost block and the independently sampled projected ray. The next test is to add these columns to the full masters and repeat separation. A different active mixture could then bind. [Diagnostic implementation](inspect_dual.py)

## Reproduction

Run from the project root. The archived inputs and mathematical checkers are read in place. The scripts write results under this experiment's folder. The CPU run needs NumPy, SciPy, Clarabel, CVXPY and PyTorch. The GPU run needs the prepared inputs, SciPy, NumPy and a CUDA-enabled PyTorch. Select an RTX 6000 in the cloud workspace. The saved CUDA results used torch 2.11.0+cu128. CPU, GPU and BLAS versions can affect active bases near degeneracies.

```sh
D="$PWD/try/qutrit-directional-pivot-lp"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
# CPU environment with the packages listed above
python3 "$D/prepare.py"
python3 "$D/membership.py"
python3 "$D/run.py" --device cpu --gate-only --output cpu-gate-replay
python3 "$D/run.py" --device cpu --batch 32 --rounds 10 --output cpu-replay
python3 "$D/export_rows.py" "$D/cpu-replay"
(cd /tmp && python3 -IS "$D/verify_rows.py" "$D/cpu-replay/exact_rows.json")
```

On the GPU host, place run.py, features.py, cases.npz and membership.json together. The output folder is relative to run.py. To regenerate the final certificate and diagnostics, copy the output directory back to the CPU checkout.

```sh
# GPU host, in the directory containing the four inputs
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py --device cuda --rounds 20 --batch 32 --output rtx-replay
# CPU host, project root, after returning rtx-replay to the experiment directory
D="$PWD/try/qutrit-directional-pivot-lp"
python3 "$D/export_rows.py" "$D/rtx-replay"
python3 "$D/inspect_dual.py" "$D/rtx-replay" > "$D/rtx-replay/analysis.json"
```

The following commands replay the delivered exact checks from an unrelated directory using only the Python standard library.

```sh
D="$PWD/try/qutrit-directional-pivot-lp"
(cd /tmp && python3 -IS "$D/verify_identities.py")
(cd /tmp && python3 -IS "$D/../qutrit-reducible-core4-proof/verify_reducible_core4.py")
(cd /tmp && python3 -IS "$D/verify_rows.py" "$D/cpu-full/exact_rows.json")
(cd /tmp && python3 -IS "$D/verify_rows.py" "$D/rtx20/exact_rows.json")
```

The RTX archive checksum verified on return was SHA-256 `8a15d2f1fd53db4a631d3498caadfdf678ee483aebaa3d3d9d9ae1784b899dff`. Each master's NPZ holds active rows, multipliers, coefficient names, labels and dual weights. The corresponding JSON holds each active frame's weights, ray coordinates and physical cost matrices. [GPU solver log](cuda20.log) · [Quadrillion workspace](https://app.quadrillion.ai/w/workspace-3968572a-41c5-497f-ac38-84c6a7facb3c)
