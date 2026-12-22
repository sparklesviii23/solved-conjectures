(c) 2026 Vlad-Andrei Pomirleanu
# SchurOp v2

This release tests a two-level operator on N2 screened electrostatics. It predicts one scalar potential and a three-component force at each input site. Each of four layers gathers a field from all sites and sends messages along 16 neighbor edges. The final state goes to a linear readout.

## Main finding

V2 reduced relative force error against v1 at both nominal widths on all 16 held-out cases. The advantage over PaiNN varied with size. The following entries are relative force errors. They average over three seeds, then over cases with equal weights.

| Evaluation group | v1-32 | v2-16 | v2-32 | PaiNN |
|---|---:|---:|---:|---:|
| Nine cases through 8,192 sites | 0.92650 | 0.21533 | 0.22847 | 0.34976 |
| Seven cases from 32,768 to 142,090 sites | 0.90189 | 0.49357 | 0.47738 | 0.36297 |
| All 16 held-out cases | 0.91573 | 0.33706 | 0.33737 | 0.35554 |
| Separate scan at 1,048,576 sites | 1.00377 | 3.42250 | 2.23848 | 1.00865 |

The million-site scan tests capacity and transfer to a different geometry. All 18 new fitted states had more force error on that scan than a zero prediction. For v2-32 the median forward took 3.107 seconds after preparation. The median supervised step took 16.510 seconds. Its combined memory charge was 6.040 GB.

## Read the evidence

- Start with [the comparison](RESULTS.md). It distinguishes small systems, the full test suite and the size sweep.
- See [the tables for all 23 inputs](COMPARISONS.md) for scores and timing by structure and size.
- Use [the complete measurement table](results/metrics.csv) for an individual model, system, seed or prediction digest. Rows include pair-capacity exclusions.
- Read [the equations](MATHEMATICS.md) for the factorization, force transformation, derivatives and error definitions.
- Read [the experimental record](research.md) for source custody, input identity, numerical checks and the development comparison.
- Use [the operating notes](handoff.md) to trace a result to its inputs and selected coefficients.

## What was measured

The reference study supplied the 53 target archives and 36 fitted checkpoints. This release adds 18 fits across six variants. All fits have 750,657 trainable scalars. The source data and the earlier fitted weights stay in the original locations. This directory contains no copy of an earlier model archive or target archive.

The matched schedule uses 24 training crops and six validation crops. The count follows the original input digest. Training runs for 4,000 updates with one crop per update. Each checkpoint selection uses only validation loss. The training seeds are 13, 29 and 53.

The held-out set contains 16 cases. The size sweep contains 12 orders. Five cases occur in both sets. The reference direct sum was calculated in binary64 and stored in binary32. All models use the same stored values for scoring. The step timer uses those values as supervision and discards the resulting optimizer state.

## Verify the files

Use the original directory layout on the local Mac. Keep the 12 prior trees in their existing locations. The programs use the existing Python environment and local Apple tools. They do not download packages. Start in the directory that contains this file.

```sh
./verify_published.py
```

This command checks the release manifest, the source enrollment, the qualification receipts, each protected tree, the result matrix, the vector plates and the resource records. It reads all protected file bytes. Allow time for the inventory scan.

To evaluate the selected checkpoints again, run

```sh
./verify_release.py --replay
```

Replay checks the saved source lock before it opens test inputs. It recomputes predictions, scores and the held-out energy probes. It does not fit a model or repeat a timing step. It requires the Det16 prediction digest to agree exactly. It requires each repeated score to have a relative difference below two parts per million.

To check the enrolled qualification without opening the test inputs, run

```sh
./verify_release.py --precheck
```

After enrollment this command verifies the recorded qualification. It does not repeat the development updates.

## Inspect the figures

Each plate has a light and a dark version. The PDFs contain vector marks and embedded Helvetica Neue fonts. The PNG files have a resolution of 300 dpi.

| Plate | PDF | PNG |
|---|---|---|
| Validation and field accuracy | [Light](./presentation/plates/plate_1_head_to_head_accuracy_light.pdf) · [Dark](./presentation/plates/plate_1_head_to_head_accuracy_dark.pdf) | [Light](./presentation/plates/plate_1_head_to_head_accuracy_light.png) · [Dark](./presentation/plates/plate_1_head_to_head_accuracy_dark.png) |
| Ablations and matched changes | [Light](./presentation/plates/plate_2_ablation_and_bugfix_attribution_light.pdf) · [Dark](./presentation/plates/plate_2_ablation_and_bugfix_attribution_dark.pdf) | [Light](./presentation/plates/plate_2_ablation_and_bugfix_attribution_light.png) · [Dark](./presentation/plates/plate_2_ablation_and_bugfix_attribution_dark.png) |
| Latency, memory and capacity | [Light](./presentation/plates/plate_3_million_site_scaling_and_memory_light.pdf) · [Dark](./presentation/plates/plate_3_million_site_scaling_and_memory_dark.pdf) | [Light](./presentation/plates/plate_3_million_site_scaling_and_memory_light.png) · [Dark](./presentation/plates/plate_3_million_site_scaling_and_memory_dark.png) |
| Ribosome and scan fields | [Light](./presentation/plates/plate_4_ribosome_and_million_site_fields_light.pdf) · [Dark](./presentation/plates/plate_4_ribosome_and_million_site_fields_dark.pdf) | [Light](./presentation/plates/plate_4_ribosome_and_million_site_fields_light.png) · [Dark](./presentation/plates/plate_4_ribosome_and_million_site_fields_dark.png) |

## How to interpret the comparison

Use only the six shared small cases to compare all 13 model families. Use the 16-case means to compare the 11 families that can run at every test size. A blank metric on an excluded row means that the required pair allocation exceeds the recorded heap policy. It does not mean zero error.

Use the 3D scan only for a comparison at the largest size. It has a different spatial distribution from the silicon series. Report the forward time and preparation time together if a workflow builds a new graph on every call. For a fixed graph, the same preparation can serve more than one checkpoint.

Device-active memory excludes the host layout. The combined measure adds resident process memory, active device memory and device cache. These quantities can overlap on unified memory. The combined measure is a conservative charge.

## Limits

The measurements describe one Apple M4 Pro with 24 GiB of unified memory. The step measurements apply to one disposable supervised update per measured state. They do not establish convergence of a million-site fit. The model predicts vectors directly. Orthogonal equivariance alone does not ensure that the vectors equal the gradient of an energy.

The project has a 400 MB storage ceiling. It checks for at least 6.5 GiB of free space. The memory stop is 8.925 GB. A resource failure stops the calculation. Keep the original inputs, source files and result records intact if a check fails. The [operating notes](handoff.md) give the first checks to make.
