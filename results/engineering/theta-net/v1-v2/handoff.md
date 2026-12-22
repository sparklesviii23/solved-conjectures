# Θ-Net v2 · Handoff

## Frozen verification failure

The frozen command `./verify_release.py --replay` fails at line 317 of
`scripts/negatives.py`. All 188 altered records were rejected. The 188 labels
contain 187 distinct strings. Lines 179 and 304 both use `Wrong graph order`.
The first changes `n` to 16,000. The second changes `rank.graph.order` to 16,384.
The required equality of label counts is false. See `results/frozen_verifier.json`.

The frozen sources and the 34 execution records are unchanged. The separate
post-run command `./verify_evidence.py --replay` checks the evidence inventory.
It records the failure, compares the full rejection sequence with the declared
cases, and runs the remaining replay and publication checks. The command does
not certify a successful frozen release. The evidence inventory includes this
additional reporting program. The pre-run inventory excludes it.

(c) 2026 Vlad-Andrei Pomirleanu

## Goal

Test exact reversible state recovery, row-streamed differentiation, two-level matrix products and four-sheet contact geometry under a fixed local memory ceiling. Compare the fitted model with the available frozen measurements.

## Assumptions

The inputs, sample counts, grouping convention and software versions are fixed. The rank certificate applies to the specified factors. The linear storage and work bounds use fixed channel counts, bounded support and bounded cell occupancy. The two-state sign decision uses only observable data and registered training controls.

## Result

The implementation contains 758,128 trainable parameters and registered numeric controls in total. The qualification used 1,428 successful tests and 168 directional comparisons. The largest output and gradient errors were 4.6211e-06 and 2.9857e-06.

The mean A RMSD was 4.21244 with rank 1 of 12. The mean A agreement was 0.49156. The D relative distance error was 0.23037.

R1 had 0 grouped hits from 634 calls. The conditional expectation was 1.46. 0 hits belonged to imposed dipoles. 0 hits belonged to coaxial welds.

R1-Scratch had 67 grouped hits from 13,667 calls. The conditional expectation was 33.43. 4 hits belonged to imposed dipoles. 18 hits belonged to coaxial welds.

The proper R1 RMSD was 15.075 Å. Agreement was 0.56546. The reflection fractions were 27.45% for R1 and 31.88% for R1-Scratch. The R2 proper RMSD and bond MAE were 1.15403 Å and 0.01178 Å.

At order 32,768 the graph took 11.00 ms to prepare, 134.17 ms to evaluate and 544.31 ms per optimizer update. Peak active memory during the update was 1.286 GB. The 131,072-site update used 4.162 GB. The 262,144-site evaluation used 3.874 GB.

The four-sheet pipeline took 1,151.78 ms at order 32,768. The selected boundary distance was 5.900 Å. The number of nonbonded clashes per site was 0.0002136.

| Check set | Pass | Fail |
|:---|---:|---:|
| Qualification | 31 | 0 |
| Primary | 40 | 8 |
| Design | 8 | 0 |
| Diagnostics | 4 | 0 |
| Integrity | 8 | 2 |

## Scope of the result

The following required checks failed. The complete specification is therefore unproved.

| Quantity | Observed | Required |
|:---|---:|---:|
| R1 grouped hits | 0 | > 0 |
| R1 grouped hits over expectation | 0 | > 1.456743754 |
| R1 entry hits | 0 | > 0 |
| R1 entry hits over expectation | 0 | > 5.200352001 |
| R1 grouped hits on imposed dipoles | 0 | > 0 |
| R1 grouped hits on coaxial welds | 0 | > 0 |
| R1 reflection fraction | 0.2745098039 | ≤ 0.2 |
| R1-Scratch reflection fraction | 0.3188405797 | < 0.3 |
| Largest interrupted development sample in bytes | 10,714,600,512 | ≤ 10,500,000,000 |
| Distinct rejection labels in the frozen verifier | 187 | = 188 |

The 10.5 GB limit covers development as well as the timed schedule. Four development processes exceeded that limit and stopped. The highest sample was 10,714,600,512 bytes. The two memory checks use separate records.

The pre-run boundary protected target coordinates. A manual inspection of the Scratch assignment file exposed several held-out identifiers and symbol strings before enrollment. Those strings had no role in the fit or in selection of numerical controls. The metadata check used no coordinates. This rules out a claim of complete input blindness.

A finite bit comparison is evidence for its listed states and shapes. It does not bound all possible floating-point inputs. The planted matrix and corridor examples test specified families. An arbitrary unobserved matrix, a dense set of contacts or a spatial cell with unbounded occupancy requires a different bound.

The grouped intervals depend on the observed distinct sequences. A true contact recovered in several conformations can change several entry counts. Such counts must not be interpreted as independent evidence.

## Failed attempt

In the first qualification rehearsal, repeated-index accumulation in the Metal endpoint gradient changed repeat signatures. One gather per leaf and a fixed reduction removed that source of variation. The early development trials and their failures are described in `research.md`.

## Evidence

The lock file is `results/theta_v2_code_lock/sha256_before_runs.txt`. The digest is `3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310`. The tests are in `results/phase/`. The per-run records are in `results/locked/`. The checked tables are in `results/theta_v2_measurements.json`. The mathematical claims and their limits are in `MATHEMATICS_THETA_V2.md`.

## Replay command

```sh
./verify_release.py --replay
```

## Next test

In a separate study, resample complete training groups and keep the fold assignments fixed. Measure the conditional change in proper rotation error and the transition from patch recruitment to selected contacts for each number of rigid stems. Validate the sign rule and the patch closure on a new split.

## Evidence replay

The original command reproduces the label failure. Use the separate command below to check the subsequent measurements and the evidence inventory.

```sh
./verify_evidence.py --replay
```
