# Ω-Net handoff

Vlad-Andrei Pomirleanu

## Goal

Implement the bounded pair layout, reversible integer shears, oriented metric solver and rigid-motion tree transport. Measure accuracy, repeatability, time and memory under the recorded budgets.

## Assumptions

The archived splits, target scores and original resource records are fixed. A permits reflection. R1 and R2 require proper rotations. The integer state uses a common finite grid within each stack. A uses an observation-correlation screen. D uses the known projection and noise scales. The controlled comparisons estimate the effects of the complete methods.

## Result

The locked implementation has 756,998 parameters. The L4 mean peak in A was 323.05 MiB. The public mean rigid errors were 15.6417 Å and 1.1498 Å for R1 and R2. The primary R1 seeds recovered 0, 0, 0 of 52 positives.

The strict numerical criterion passed 12 of 12 CUDA cases at initialization. It passed 12 of 12 CUDA cases with the fitted checkpoint. The fitted CPU comparison passed 5 of 6 cases. All 101 protected digests matched. Total billed cost was USD 7.10637207. The last container count was 0.

## Failed attempt

The primary R1 metric branch has a lower limit of 8.93510 Å on eligible pairs. The separate corrected run recovered 0, 0, 0 positives per seed. The same test set was already known. This follow-up does not replace the original result. The first CUDA development run also failed on a noncontiguous input. The final implementation uses contiguous inputs for that operation.

The benchmarked arithmetic lost significant bits in a block of subnormal values. Version 0.1.2 extends the shift range. The [separate replay](RESULTS_OMEGA.md#full-exponent-correction) checks the correction against the original arrays.

## Evidence

[Numerical report](RESULTS_OMEGA.md) · [Raw test groups](results/omega_summary.json) · [Unrounded criteria](results/omega_decisions.json) · [Certificate](results/certificate.json) · [Cost ledger](results/modal_ledger.json) · [Derivations and proof limits](MATHEMATICS.md)

## Replay

Use the environment in [the reproduction guide](README.md). Run the following commands at the project root.

```sh
export PYTHONPATH=src:protocol
python scripts/verify.py
python scripts/evidence_tests.py
python scripts/replay.py --engine cpu
python scripts/predict.py --engine cpu --sample val64
```

## Next test

Use an untouched, identity-disjoint set with overlapping order distributions for training, selection and testing. Keep identical observations in one group. Report the number of distinct inputs and the number of structures. Before inspecting the targets, fix the candidate budget and evaluation cutoffs. Report recall, precision, the number of cases with hits and the change in global error. For numerical reproducibility, repeat the fitted comparison for independent checkpoints.
