# Ω-Net · Numerical and systems results

Vlad-Andrei Pomirleanu

[Test results](#test-results) · [Hardware](#hardware-measurements) · [Numerical reproducibility](#numerical-reproducibility) · [Range study](#separate-r1-range-study) · [Repeated inputs](#repeated-inputs-and-order-ranges) · [Fitted comparison](#separate-comparison-after-training) · [Arithmetic correction](#full-exponent-correction) · [Figures](#figures)

## Findings

The table gives test means. Lower values are better. The last column subtracts the best archived mean from the Ω-Net mean.

| Device | Set | Measure | Ω-Net | KBC-Net | Best reference | Reference | Difference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L4 | A | RMSD | 4.41391 | 4.60396 | Pairmixer | 4.30254 | 0.11137 |
| L4 | R1 | RMSD (Å) | 15.64171 | 18.95868 | Pairmixer | 16.70478 | -1.06307 |
| L4 | R2 | RMSD (Å) | 1.14980 | 1.60776 | Dense Pairformer | 1.19791 | -0.04811 |
| L4 | D | relative distance error | 0.25355 | 0.24180 | KBC-Net | 0.24180 | 0.01175 |
| M4 Pro | A | RMSD | 4.41987 | 4.50965 | Pairmixer | 4.44163 | -0.02175 |
| M4 Pro | D | relative distance error | 0.25549 | 0.24028 | KBC-Net | 0.24028 | 0.01521 |

- On **R1**, the primary seeds recovered 0, 0, 0 of 52 positives. The corresponding call counts were 579, 422, 285.

- The 34 R1 test structures had **9 distinct inputs**. The positives covered 14 distinct combinations of input and index pair. The [grouped analysis](#repeated-inputs-and-order-ranges) accounts for repeated cases.

- On **A validation**, contact recovery was 99.31% with the span screen and 6.83% without it at fixed weights. The input generator adds a shared random component to each contact. The screen uses that covariance. This experiment cannot attribute the result to geometry alone.

- The **separate R1 range study** recovered 0, 0, 0 positives from 799, 637, 411 calls. The change followed the primary evaluation and reused the same split.

- At **initialization**, the largest relative GPU output error was 0.000002348. The largest relative gradient error was 0.000007389. The strict cross-device verdict was PASS.

- **After training**, the separate comparison passed 12 of 12 GPU cases. The maximum relative GPU gradient error was 0.000008212. The CPU passed 5 of 6 cases. Its maximum relative gradient error was 0.00001364.

- In the largest forward test, the **A100** evaluated 65,536 vertices in 2.887 s. The peak allocation was 14.531 GB.

- On **L4**, the mean training peak in A was 323.05 MiB. The KBC-Net peak was 15.33 times this value. This comparison changes the entire implementation.

- The **storage comparison** at 256 vertices changes only the storage and recomputation policy. The ratio of full-tape peak to reconstruction peak was 1.323 on L4 and 0.903 on M4 Pro. A value below one means that reconstruction used more memory.

- **L4 training** took 246.80 ms per update on R1 and 7.04 ms on R2. At 20 vertices the R2 mean was 7.742 ms. Fixed-input replay with a simpler loss had a median of 4.749 ms at that order.

## Evidence and test coverage

The input check prepared 3,483 examples with only the features, observations and edge list. The R1 split check repeated 8,826 global alignments across splits. The R2 splits have no common identifier, scaffold or canonical string. The input operator retained all 9,448 R2 test edges. The maximum test degree was 4.

The independent check recomputed all distances from 6 sets of MLX reference coordinates. The largest relative discrepancy after the model's length regularization was 0.0000001127. The largest measured rank of the unregularized squared-distance matrices was 5. The reference arrays are initialization diagnostics. They contain no fitted checkpoints.

The lock covers 62 files. The lock time was 2026-12-18T20:53:32.901242+00:00. The SHA-256 digest is `5ad44c00e45a6d63c5494b5a0ac8504476d5b1dffdfefe6351f879f5ab5af482`. The protected manifest contains 101 files. The legacy suite reported 42 passed in 13.90s.

The manifests before and after the runs are identical. All protected files retained their original digests.

| Host | Engine | Library | Version | Tests passed |
| --- | --- | --- | --- | --- |
| M4 Pro | cpu | torch | 2.15.0 | 73 |
| M4 Pro | mlx | mlx | 0.32.5 | 73 |
| M4 Pro | metal | mlx | 0.32.5 | 73 |
| L4 | cuda | torch | 2.8.0+cu128 | 73 |
| A100 80 GB | cuda | torch | 2.8.0+cu128 | 73 |

## Numerical criteria

The primary table has **47 PASS** and **10 FAIL** results across 57 checks. These counts exclude the later range, checkpoint and arithmetic studies. Several checks use the same observations. The counts have no statistical interpretation.

Each row evaluates the stated inequality before rounding. Rows with different execution modes test different claims. A tolerance applies to the measured cases only. The historical decisions have a separate table.

| Group | Check | Value | Requirement | Verdict |
| --- | --- | --- | --- | --- |
| primary | M4 repeat mismatches | 0 | = 0 | PASS |
| primary | CPU repeat mismatches | 0 | = 0 | PASS |
| primary | CPU output | 0.000001722 | < 0.00001 | PASS |
| primary | CPU gradient | 0.000008672 | < 0.00001 | PASS |
| primary | CPU discrete mismatches | 0 | = 0 | PASS |
| primary | L4 repeat mismatches | 0 | = 0 | PASS |
| primary | L4 output | 0.000001249 | < 0.00001 | PASS |
| primary | L4 gradient | 0.000005427 | < 0.00001 | PASS |
| primary | L4 discrete mismatches | 0 | = 0 | PASS |
| primary | A100 repeat mismatches | 0 | = 0 | PASS |
| primary | A100 output | 0.000001144 | < 0.00001 | PASS |
| primary | A100 gradient | 0.000005537 | < 0.00001 | PASS |
| primary | A100 discrete mismatches | 0 | = 0 | PASS |
| challenge | M4 repeat mismatches | 0 | = 0 | PASS |
| challenge | L4 repeat mismatches | 0 | = 0 | PASS |
| challenge | L4 output | 0.000002348 | < 0.00001 | PASS |
| challenge | L4 gradient | 0.000007097 | < 0.00001 | PASS |
| challenge | L4 discrete mismatches | 0 | = 0 | PASS |
| challenge | A100 repeat mismatches | 0 | = 0 | PASS |
| challenge | A100 output | 0.000001761 | < 0.00001 | PASS |
| challenge | A100 gradient | 0.000007389 | < 0.00001 | PASS |
| challenge | A100 discrete mismatches | 0 | = 0 | PASS |
| L4 live | N = 20 forward | 29.876009 ms | < 5 ms | FAIL |
| L4 live | N = 20 step | 96.756837 ms | < 8 ms | FAIL |
| L4 live | N = 20 tighter step | 96.756837 ms | < 5 ms | FAIL |
| L4 replay | N = 20 forward | 1.532236 ms | < 5 ms | PASS |
| L4 replay | N = 20 step | 4.749151 ms | < 8 ms | PASS |
| L4 replay | N = 20 tighter step | 4.749151 ms | < 5 ms | PASS |
| L4 live | N = 48 forward | 29.604791 ms | < 5 ms | FAIL |
| L4 live | N = 48 step | 97.955549 ms | < 8 ms | FAIL |
| L4 replay | N = 48 forward | 1.770576 ms | < 5 ms | PASS |
| L4 replay | N = 48 step | 5.938997 ms | < 8 ms | PASS |
| M4_A | RMSD vs KBC-Net | 4.419874 | < 4.509652 | PASS |
| M4_A | RMSD vs Dense | 4.419874 | < 4.664601 | PASS |
| M4_A | RMSD vs Pairmixer | 4.419874 | < 4.441626 | PASS |
| M4_D | D1 squared error | 0.409012 | ≥ 0.178591 | PASS |
| M4_D | D2 distance error | 0.255493 | ≤ 0.277316 | PASS |
| M4_D | D3 distance vs Dense | 0.255493 | < 0.398056 | PASS |
| L4_A | RMSD vs KBC-Net | 4.413909 | < 4.603957 | PASS |
| L4_A | RMSD vs Dense | 4.413909 | < 4.36538 | FAIL |
| L4_A | RMSD vs Pairmixer | 4.413909 | < 4.302543 | FAIL |
| L4_A | training peak | 323.047201 MiB | ≤ 350 MiB | PASS |
| L4_A | peak reduction | 15.326174 × | > 14 × | PASS |
| L4_D | D1 squared error | 0.405478 | ≥ 0.178591 | PASS |
| L4_D | D2 distance error | 0.253551 | ≤ 0.277316 | PASS |
| L4_D | D3 distance vs Dense | 0.253551 | < 0.414171 | PASS |
| L4_R1 | RMSD vs KBC-Net | 15.641712 Å | < 18.958679 Å | PASS |
| L4_R1 | RMSD vs Dense | 15.641712 Å | < 16.801175 Å | PASS |
| L4_R1 | RMSD vs Pairmixer | 15.641712 Å | < 16.704784 Å | PASS |
| L4_R1 | recall vs KBC-Net | 0 | > 0 | FAIL |
| L4_R1 | actual training step | 246.796546 ms | < 8 ms | FAIL |
| L4_R1 | step speed ratio | 1.750121 × | > 17 × | FAIL |
| L4_R2 | RMSD vs KBC-Net | 1.149797 Å | < 1.607756 Å | PASS |
| L4_R2 | RMSD vs Dense | 1.149797 Å | < 1.197906 Å | PASS |
| L4_R2 | RMSD vs Pairmixer | 1.149797 Å | < 1.203831 Å | PASS |
| L4_R2 | actual training step | 7.040501 ms | < 8 ms | PASS |
| L4_R2 | step speed ratio | 58.587226 × | > 17 × | PASS |

## Test results

Each entry gives the arithmetic mean and sample standard deviation over 3 seeds. Each seed uses the same test split. The archived controls use the same device, split, training time and score definition. The objective, prior information, optimizer implementation and number of updates can differ. The measurements do not isolate an architectural effect.

A permits reflection. R1 and R2 require a proper rotation. Public lengths are in ångströms. The overlap column gives a percentage. Agreement and recall are fractions. The arrows show the preferred directions. The original metric definitions are in `protocol/design.json`.

A and D use generated inputs. R1 uses single-chain C4′ coordinates from RCSB PDB. R2 uses QM9 conformations. The assignments are in `pdb_rna_splits.json` and `mol3d_splits.json`. The maximum R1 identity across splits was 39.7260%. The identity calculation divides identical columns by the global alignment length. R1 includes the sequence and a random field generated from the input graph. No multiple sequence alignment enters the model.

| Set | Train | Validation | Test | Test order | s per seed | Selection |
| --- | --- | --- | --- | --- | --- | --- |
| M4 / A | 190 | 48 | 72 | 64–256 | 600 | maximum validation agreement |
| M4 / D | 128 | 24 | 32 | 64–128 | 300 | minimum validation dist |
| L4 / A | 190 | 48 | 72 | 64–256 | 600 | maximum validation agreement |
| L4 / D | 128 | 24 | 32 | 64–128 | 300 | minimum validation dist |
| L4 / R1 | 127 | 28 | 34 | 45–52 | 60 | maximum validation agreement |
| L4 / R2 | 2,000 | 300 | 500 | 16–24 | 60 | minimum validation mae |

### M4 Pro / A

| Model | Parameters | RMSD ↓ | Agreement ↑ | Recall ↑ | Overlap (%) ↓ |
| --- | --- | --- | --- | --- | --- |
| Dense Pairformer | 762,049 | 4.6646 ± 0.2335 | 0.4386 ± 0.0020 | 0.9626 ± 0.0302 | 2.3067 ± 0.3343 |
| Pairmixer | 752,779 | 4.4416 ± 0.1240 | 0.4417 ± 0.0044 | 0.9923 ± 0.0041 | 2.0759 ± 0.2953 |
| EGNN | 754,446 | 7.5122 ± 1.4188 | 0.3175 ± 0.0577 | 0.5131 ± 0.1241 | 0.4256 ± 0.0334 |
| KBC-Net | 763,878 | 4.5097 ± 0.0600 | 0.4951 ± 0.0006776 | 0.9904 ± 0.0058 | 0.00005718 ± 0.00004952 |
| Ω-Net | 756,998 | 4.4199 ± 0.0322 | 0.4810 ± 0.0026 | 0.9826 ± 0 | 0.1532 ± 0.0070 |

A strict win requires a better unrounded mean. A tie fails this comparison. The count in parentheses gives the number of matching seed indices with a better result. These counts do not measure statistical significance.

| Ω-Net vs | RMSD | Agreement | Recall | Overlap (%) |
| --- | --- | --- | --- | --- |
| Dense Pairformer | PASS (2/3) | PASS (3/3) | PASS (2/3) | PASS (3/3) |
| Pairmixer | PASS (1/3) | PASS (3/3) | FAIL (0/3) | PASS (3/3) |
| EGNN | PASS (3/3) | PASS (3/3) | PASS (3/3) | PASS (3/3) |
| KBC-Net | PASS (3/3) | FAIL (0/3) | FAIL (0/3) | FAIL (0/3) |

### M4 Pro / D

| Model | Parameters | Distance error ↓ | Squared-distance error ↓ |
| --- | --- | --- | --- |
| Dense Pairformer | 762,049 | 0.3981 ± 0.0260 | 0.5701 ± 0.0372 |
| Pairmixer | 752,779 | 0.4073 ± 0.0056 | 0.5846 ± 0.0061 |
| EGNN | 754,446 | 0.3921 ± 0.0054 | 0.6374 ± 0.0167 |
| KBC-Net | 763,878 | 0.2403 ± 0.0003418 | 0.3824 ± 0.0005897 |
| Ω-Net | 756,998 | 0.2555 ± 0.0007976 | 0.4090 ± 0.0016 |

A strict win requires a better unrounded mean. A tie fails this comparison. The count in parentheses gives the number of matching seed indices with a better result. These counts do not measure statistical significance.

| Ω-Net vs | Distance error | Squared-distance error |
| --- | --- | --- |
| Dense Pairformer | PASS (3/3) | PASS (3/3) |
| Pairmixer | PASS (3/3) | PASS (3/3) |
| EGNN | PASS (3/3) | PASS (3/3) |
| KBC-Net | FAIL (0/3) | FAIL (0/3) |

The smallest per-case difference between the observed squared-distance error and its rank bound was 0.201816. The number of violations across all cases and seeds was 0.

The target squared distances have rank 12. The mean lower bound on squared-distance error is 0.178591. The numerical stress reference for distance error is 0.221853. The proximity test uses a factor of 1.25. The reference has no certificate of global optimality. The lower bound applies to squared distances only.

### L4 / A

| Model | Parameters | RMSD ↓ | Agreement ↑ | Recall ↑ | Overlap (%) ↓ |
| --- | --- | --- | --- | --- | --- |
| Dense Pairformer | 762,049 | 4.3654 ± 0.0545 | 0.4523 ± 0.0018 | 0.9811 ± 0.0201 | 2.0135 ± 0.3482 |
| Pairmixer | 752,779 | 4.3025 ± 0.0541 | 0.4512 ± 0.0080 | 0.9934 ± 0.0027 | 2.2302 ± 0.2901 |
| EGNN | 754,446 | 6.3133 ± 0.1694 | 0.3747 ± 0.0067 | 0.6157 ± 0.0391 | 0.5578 ± 0.0265 |
| KBC-Net | 763,878 | 4.6040 ± 0.0521 | 0.4874 ± 0.0002986 | 0.9842 ± 0.0079 | 0.00001430 ± 0.00002476 |
| Ω-Net | 756,998 | 4.4139 ± 0.0447 | 0.4825 ± 0.0043 | 0.9826 ± 0 | 0.2223 ± 0.0977 |

A strict win requires a better unrounded mean. A tie fails this comparison. The count in parentheses gives the number of matching seed indices with a better result. These counts do not measure statistical significance.

| Ω-Net vs | RMSD | Agreement | Recall | Overlap (%) |
| --- | --- | --- | --- | --- |
| Dense Pairformer | FAIL (1/3) | PASS (3/3) | PASS (1/3) | PASS (3/3) |
| Pairmixer | FAIL (0/3) | PASS (3/3) | FAIL (0/3) | PASS (3/3) |
| EGNN | PASS (3/3) | PASS (3/3) | PASS (3/3) | PASS (3/3) |
| KBC-Net | PASS (3/3) | FAIL (0/3) | FAIL (2/3) | FAIL (0/3) |

### L4 / D

| Model | Parameters | Distance error ↓ | Squared-distance error ↓ |
| --- | --- | --- | --- |
| Dense Pairformer | 762,049 | 0.4142 ± 0.0174 | 0.5943 ± 0.0230 |
| Pairmixer | 752,779 | 0.4079 ± 0.0050 | 0.5840 ± 0.0052 |
| EGNN | 754,446 | 0.3873 ± 0.0022 | 0.6334 ± 0.0077 |
| KBC-Net | 763,878 | 0.2418 ± 0.00005328 | 0.3851 ± 0.0005769 |
| Ω-Net | 756,998 | 0.2536 ± 0.0017 | 0.4055 ± 0.0022 |

A strict win requires a better unrounded mean. A tie fails this comparison. The count in parentheses gives the number of matching seed indices with a better result. These counts do not measure statistical significance.

| Ω-Net vs | Distance error | Squared-distance error |
| --- | --- | --- |
| Dense Pairformer | PASS (3/3) | PASS (3/3) |
| Pairmixer | PASS (3/3) | PASS (3/3) |
| EGNN | PASS (3/3) | PASS (3/3) |
| KBC-Net | FAIL (0/3) | FAIL (0/3) |

The smallest per-case difference between the observed squared-distance error and its rank bound was 0.189747. The number of violations across all cases and seeds was 0.

The target squared distances have rank 12. The mean lower bound on squared-distance error is 0.178591. The numerical stress reference for distance error is 0.221853. The proximity test uses a factor of 1.25. The reference has no certificate of global optimality. The lower bound applies to squared distances only.

### L4 / R1

| Model | Parameters | RMSD ↓ | Agreement ↑ | TM score ↑ | Recall ↑ | Overlap (%) ↓ |
| --- | --- | --- | --- | --- | --- | --- |
| Dense Pairformer | 762,049 | 16.8012 ± 0.5376 | 0.1672 ± 0.0143 | 0.0416 ± 0.0031 | 0 ± 0 | 0.2470 ± 0.0185 |
| Pairmixer | 752,779 | 16.7048 ± 0.7927 | 0.1688 ± 0.0129 | 0.0462 ± 0.0084 | 0 ± 0 | 0.2439 ± 0.0593 |
| EGNN | 754,446 | 24.3801 ± 1.4760 | 0.0971 ± 0.0174 | 0.0225 ± 0.0031 | 0 ± 0 | 0.1329 ± 0.0947 |
| KBC-Net | 763,878 | 18.9587 ± 0.5839 | 0.2895 ± 0.0338 | 0.0349 ± 0.0027 | 0 ± 0 | 0.0042 ± 0.0072 |
| Ω-Net | 756,998 | 15.6417 ± 0.1600 | 0.3480 ± 0.0005896 | 0.0455 ± 0.0020 | 0 ± 0 | 0.0574 ± 0.0360 |

A strict win requires a better unrounded mean. A tie fails this comparison. The count in parentheses gives the number of matching seed indices with a better result. These counts do not measure statistical significance.

| Ω-Net vs | RMSD | Agreement | TM score | Recall | Overlap (%) |
| --- | --- | --- | --- | --- | --- |
| Dense Pairformer | PASS (3/3) | PASS (3/3) | PASS (2/3) | FAIL (tie) | PASS (3/3) |
| Pairmixer | PASS (3/3) | PASS (3/3) | FAIL (1/3) | FAIL (tie) | PASS (3/3) |
| EGNN | PASS (3/3) | PASS (3/3) | PASS (3/3) | FAIL (tie) | PASS (2/3) |
| KBC-Net | PASS (3/3) | PASS (3/3) | PASS (3/3) | FAIL (tie) | FAIL (0/3) |

### L4 / R2

| Model | Parameters | RMSD ↓ | Pair MAE ↓ | Bond MAE ↓ | Overlap (%) ↓ |
| --- | --- | --- | --- | --- | --- |
| Dense Pairformer | 762,049 | 1.1979 ± 0.0228 | 0.4647 ± 0.0271 | 0.3233 ± 0.0350 | 3.8991 ± 0.1553 |
| Pairmixer | 752,779 | 1.2038 ± 0.0355 | 0.3870 ± 0.0172 | 0.2544 ± 0.0373 | 3.6897 ± 0.1113 |
| EGNN | 754,446 | 1.7656 ± 0.0217 | 0.6196 ± 0.0160 | 0.3271 ± 0.0037 | 0.5633 ± 0.0785 |
| KBC-Net | 763,878 | 1.6078 ± 0.0254 | 0.5085 ± 0.0083 | 0.2231 ± 0.0117 | 0.0247 ± 0.0135 |
| Ω-Net | 756,998 | 1.1498 ± 0.0290 | 0.3575 ± 0.0107 | 0.1423 ± 0.0092 | 0.0368 ± 0.0378 |

A strict win requires a better unrounded mean. A tie fails this comparison. The count in parentheses gives the number of matching seed indices with a better result. These counts do not measure statistical significance.

| Ω-Net vs | RMSD | Pair MAE | Bond MAE | Overlap (%) |
| --- | --- | --- | --- | --- |
| Dense Pairformer | PASS (3/3) | PASS (3/3) | PASS (3/3) | PASS (3/3) |
| Pairmixer | PASS (2/3) | PASS (3/3) | PASS (3/3) | PASS (3/3) |
| EGNN | PASS (3/3) | PASS (3/3) | PASS (3/3) | PASS (3/3) |
| KBC-Net | PASS (3/3) | PASS (3/3) | PASS (3/3) | FAIL (2/3) |

### R1 contact counts

A contact requires a distance below 8 Å and an index separation of at least 12. Each eligible unordered pair enters the count once per seed. The seed evaluations reuse the same targets. A dash indicates undefined precision when the predicted set is empty.

| Seed | Eligible | Positives | Predicted | Hits | False positive | Missed | Recall | Precision | Prevalence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 25,443 | 52 | 579 | 0 | 579 | 52 | 0 | 0 | 0.002044 |
| 1 | 25,443 | 52 | 422 | 0 | 422 | 52 | 0 | 0 | 0.002044 |
| 2 | 25,443 | 52 | 285 | 0 | 285 | 52 | 0 | 0 | 0.002044 |

Only 18 test cases contain positive pairs. The descriptive control holds the number of predictions in each case fixed. It assumes uniform sampling without replacement from that case. Its expected hit count equals the sum of predictions times the positive fraction in each case. The zero-hit probability assumes independent case draws. This calculation does not test a predeclared hypothesis.

| Seed | Cases with predictions | Cases with hits | Hits | Expected uniform hits | Probability of zero |
| --- | --- | --- | --- | --- | --- |
| 0 | 34 | 0 | 0 | 1.771 | 0.1639 |
| 1 | 34 | 0 | 0 | 1.368 | 0.2485 |
| 2 | 34 | 0 | 0 | 0.677 | 0.5051 |

Every archived control recovered zero of the 52 positives. The archived summary gives recall only. It cannot establish the number of calls or precision for those controls.

Across repeated predictions, 0 of 1,286 calls were correct. The pooled precision was 0.0000%. The positive fraction was 0.2044%. The repeated calls are dependent. These counts do not establish recovery on a new split.

### Repeated inputs and order ranges

This analysis followed the test runs. An input group contains byte-identical feature, field and edge arrays with the same shapes and types. These groups also match the groups of identical sequences. The reference coordinates can differ within one group. The official scores keep every case.

| R1 split | Structures | Distinct inputs | Order range | Dense | Sparse |
| --- | --- | --- | --- | --- | --- |
| Training | 127 | 74 | 53–128 | 57 | 70 |
| Validation | 28 | 14 | 161–267 | 0 | 28 |
| Test | 34 | 9 | 45–52 | 34 | 0 |

Each validation case used the sparse representation. Each test case used the dense representation. Thus validation selected the checkpoint on a different range of orders and a different representation. This comparison cannot separate these effects.

The test set has 6,496 distinct combinations of input and eligible index pair. At least one structure has a positive label for 14 combinations. The largest positive group contributes 35 of 52 positive observations from 7 pairs across 5 structures.

| Group | Structures | Order | Eligible pairs | Positive observations | Positive in any | Positive in all | Conflicts |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 45 | 561 | 0 | 0 | 0 | 0 |
| 2 | 5 | 52 | 820 | 35 | 7 | 7 | 0 |
| 3 | 9 | 52 | 820 | 0 | 0 | 0 | 0 |
| 4 | 2 | 50 | 741 | 5 | 3 | 2 | 1 |
| 5 | 7 | 48 | 666 | 7 | 1 | 1 | 0 |
| 6 | 3 | 49 | 703 | 3 | 1 | 1 | 0 |
| 7 | 5 | 50 | 741 | 0 | 0 | 0 | 0 |
| 8 | 1 | 50 | 741 | 0 | 0 | 0 | 0 |
| 9 | 1 | 49 | 703 | 2 | 2 | 2 | 0 |

For a deterministic binary prediction, identical inputs must receive the same label for each pair. The minimum error count over all such assignments is 1. With zero false calls, an assignment can recover at most 51 positive observations. Full recall requires at least 53 calls. These exact limits use the observed labels. They impose no three-dimensional feasibility constraint.

A second uniform control selects a subset once per distinct input. The same subset applies to all structures in the group. Selection is independent across groups. The observed number of calls agrees within every group. Equal counts alone cannot establish equal predicted sets. The probability below applies only to the stated sampling rule.

| Study | Seed | Selected pairs across inputs | Calls across structures | Actual hits | Expected hits | Probability of zero |
| --- | --- | --- | --- | --- | --- | --- |
| Primary | 0 | 180 | 579 | 0 | 1.771 | 0.6077 |
| Primary | 1 | 111 | 422 | 0 | 1.368 | 0.7128 |
| Primary | 2 | 89 | 285 | 0 | 0.677 | 0.8149 |
| Range change | 0 | 237 | 799 | 0 | 1.293 | 0.6723 |
| Range change | 1 | 183 | 637 | 0 | 0.962 | 0.7319 |
| Range change | 2 | 124 | 411 | 0 | 1.120 | 0.7287 |

The [input census](results/r1_inputs.json) gives case indices and label pattern counts. The [mathematical specification](MATHEMATICS.md#repeated-inputs) gives the counting argument. Neither control estimates the probability of success on unseen inputs.

### Effect of the rotation constraint

The unrestricted fit permits a reflection. The last column gives the mean fraction of cases in which the unrestricted solution used a reflection. The fit measures a property of the reported coordinates. It does not identify a causal failure mechanism.

| Set | Official RMSD | Unrestricted RMSD | Reflected fraction |
| --- | --- | --- | --- |
| M4_A | 4.4199 ± 0.0322 | 4.4199 ± 0.0322 | 0.4861 ± 0.0481 |
| L4_A | 4.4139 ± 0.0447 | 4.4139 ± 0.0447 | 0.5046 ± 0.0699 |
| L4_R1 | 15.6417 ± 0.1600 | 15.2731 ± 0.1686 | 0.5000 ± 0.1837 |
| L4_R2 | 1.1498 ± 0.0290 | 1.0175 ± 0.0265 | 0.3207 ± 0.0205 |

## Training and selection

The clock starts after preparation and input synchronization. It includes the forward pass, derivatives, optimizer, moving average and output synchronization. The last update can cross the time limit. Validation and input preparation are outside the training clock. The run time includes preparation, validation, omissions and test scoring after initialization. The first best validation checkpoint determines the weights. The test score has no role in selection.

The original KBC-Net prediction time on R1 was 142.07 ms. The training time per update was 431.92 ms. The speed ratio uses training seconds divided by steps for each seed. The ratio compares the means of those seed averages. Graph capture and replay use matching buffer shapes on CUDA for A, D and R2. R1 uses ordinary execution.

| Set | Ω step (ms) | KBC step (ms) | Speed ratio | Ω peak (MiB) | KBC peak (MiB) | Peak ratio |
| --- | --- | --- | --- | --- | --- | --- |
| M4_A | 100.59 ± 1.56 | 171.10 ± 3.75 | 1.70 | 920.36 ± 1.12 | 3,000.02 ± 0.31 | 3.26 |
| M4_D | 63.09 ± 2.92 | 113.75 ± 0.80 | 1.80 | 476.94 ± 3.96 | 1,777.01 ± 24.26 | 3.73 |
| L4_A | 33.33 ± 0.33 | 544.97 ± 1.12 | 16.35 | 323.05 ± 1.81 | 4,951.08 ± 1.41 | 15.33 |
| L4_D | 19.29 ± 0.14 | 438.06 ± 8.38 | 22.71 | 232.14 ± 1.44 | 3,389.68 ± 3.90 | 14.60 |
| L4_R1 | 246.80 ± 37.53 | 431.92 ± 9.26 | 1.75 | 245.74 ± 3.66 | 3,421.52 ± 6.49 | 13.92 |
| L4_R2 | 7.04 ± 0.41 | 412.48 ± 12.51 | 58.59 | 203.73 ± 0.001761 | 1,393.18 ± 24.11 | 6.84 |

The peak gives the maximum allocation during training and validation. CUDA reserved memory appears separately below. The system comparison includes changes to data residency and optimizer execution. It does not measure the effect of integer reversal alone. The A memory target applies to the complete mixed-order training run.

| Set | Seed | Updates | Selected | Train s | Prep s | Run s | Mean ms | P50 ms | P95 ms | Replays | Peak MiB | Reserved MiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M4_A | 0 | 5,861 | 5,861 | 600.07 | 8.18 | 631.73 | 102.38 | 107.23 | 158.22 | 0 | 919.71 | — |
| M4_A | 1 | 6,010 | 3,568 | 600.13 | 7.96 | 631.33 | 99.85 | 104.59 | 152.92 | 0 | 921.65 | — |
| M4_A | 2 | 6,029 | 4,576 | 600.10 | 8.03 | 631.51 | 99.54 | 103.82 | 152.45 | 0 | 919.72 | — |
| M4_D | 0 | 4,792 | 2,788 | 300.00 | 3.69 | 306.27 | 62.61 | 86.86 | 98.08 | 0 | 480.45 | — |
| M4_D | 1 | 4,965 | 4,456 | 300.08 | 3.83 | 306.55 | 60.44 | 43.03 | 94.12 | 0 | 472.65 | — |
| M4_D | 2 | 4,530 | 1,429 | 300.02 | 3.71 | 306.61 | 66.23 | 42.96 | 104.28 | 0 | 477.73 | — |
| L4_A | 0 | 17,807 | 7,769 | 600.00 | 110.28 | 757.44 | 33.69 | 33.01 | 56.12 | 17,804 | 325.05 | 754.00 |
| L4_A | 1 | 18,045 | 8,081 | 600.04 | 109.12 | 753.45 | 33.25 | 32.91 | 56.33 | 18,042 | 322.56 | 756.00 |
| L4_A | 2 | 18,157 | 8,070 | 600.00 | 107.05 | 750.02 | 33.05 | 32.90 | 56.48 | 18,154 | 321.53 | 754.00 |
| L4_D | 0 | 15,519 | 9,241 | 300.01 | 54.63 | 361.35 | 19.33 | 30.24 | 30.49 | 15,517 | 231.31 | 438.00 |
| L4_D | 1 | 15,458 | 13,896 | 300.02 | 55.02 | 361.91 | 19.41 | 30.27 | 30.56 | 15,456 | 231.31 | 442.00 |
| L4_D | 2 | 15,675 | 15,675 | 300.00 | 56.95 | 364.00 | 19.14 | 7.99 | 30.48 | 15,673 | 233.80 | 438.00 |
| L4_R1 | 0 | 209 | 112 | 60.10 | 1.03 | 82.92 | 287.54 | 251.39 | 282.19 | 0 | 241.53 | 442.00 |
| L4_R1 | 1 | 251 | 251 | 60.05 | 1.37 | 81.16 | 239.23 | 262.01 | 334.72 | 0 | 248.25 | 450.00 |
| L4_R1 | 2 | 281 | 281 | 60.03 | 1.41 | 79.91 | 213.62 | 246.66 | 282.98 | 0 | 247.42 | 448.00 |
| L4_R2 | 0 | 7,992 | 7,992 | 60.01 | 16.52 | 173.89 | 7.51 | 6.32 | 6.53 | 7,985 | 203.73 | 240.00 |
| L4_R2 | 1 | 8,834 | 8,834 | 60.00 | 17.35 | 171.13 | 6.79 | 6.26 | 6.44 | 8,827 | 203.73 | 240.00 |
| L4_R2 | 2 | 8,797 | 8,797 | 60.00 | 17.62 | 171.99 | 6.82 | 6.30 | 6.48 | 8,790 | 203.73 | 240.00 |

### Prediction and data preparation

A uses the largest test order for latency. The other sets use every test example. Preparation gives the mean over the entire test set. D has no archived latency in the comparison table.

| Set | Preparation (ms) | Ω prediction (ms) | KBC prediction (ms) |
| --- | --- | --- | --- |
| M4_A | 1.248 ± 0.017 | 52.066 ± 0.590 | 76.692 ± 4.443 |
| M4_D | 0.746 ± 0.065 | 19.264 ± 1.573 | — |
| L4_A | 5.766 ± 0.230 | 65.096 ± 2.491 | 136.919 ± 3.121 |
| L4_D | 3.758 ± 0.128 | 43.208 ± 1.775 | — |
| L4_R1 | 3.101 ± 0.122 | 44.160 ± 19.088 | 142.068 ± 3.370 |
| L4_R2 | 1.918 ± 0.014 | 30.444 ± 0.379 | 141.439 ± 1.983 |

### Observed small-order training steps

The mean of the per-seed R2 step times at exactly 20 vertices was 7.7424 ms. The tighter 5 ms target gave FAIL. These steps use the complete training objective. The fixed-input probe uses a different objective.

| Seed | Order | Sampled updates | Mean ms | P50 ms | P95 ms |
| --- | --- | --- | --- | --- | --- |
| 0 | 20 | 947 | 7.2117 | 6.4307 | 6.5826 |
| 1 | 20 | 984 | 7.0519 | 6.3782 | 6.4914 |
| 2 | 20 | 981 | 8.9636 | 6.4147 | 6.5326 |

### Scores by seed

| Set | Seed | RMSD | Agreement | Recall | Overlap (%) |
| --- | --- | --- | --- | --- | --- |
| M4_A | 0 | 4.456454 | 0.480955 | 0.982639 | 0.158928 |
| M4_A | 1 | 4.395787 | 0.483571 | 0.982639 | 0.145430 |
| M4_A | 2 | 4.407382 | 0.478453 | 0.982639 | 0.155137 |
| L4_A | 0 | 4.390569 | 0.485083 | 0.982639 | 0.170048 |
| L4_A | 1 | 4.465443 | 0.477556 | 0.982639 | 0.334959 |
| L4_A | 2 | 4.385715 | 0.484986 | 0.982639 | 0.161876 |

| Set | Seed | Distance error | Squared-distance error |
| --- | --- | --- | --- |
| M4_D | 0 | 0.255292 | 0.408625 |
| M4_D | 1 | 0.256372 | 0.410817 |
| M4_D | 2 | 0.254815 | 0.407592 |
| L4_D | 0 | 0.255548 | 0.407955 |
| L4_D | 1 | 0.252378 | 0.404753 |
| L4_D | 2 | 0.252726 | 0.403726 |

| Set | Seed | RMSD | Agreement | TM score | Recall | Overlap (%) |
| --- | --- | --- | --- | --- | --- | --- |
| L4_R1 | 0 | 15.823684 | 0.347427 | 0.043436 | 0 | 0.096141 |
| L4_R1 | 1 | 15.578480 | 0.348004 | 0.045621 | 0 | 0.050907 |
| L4_R1 | 2 | 15.522973 | 0.348606 | 0.047422 | 0 | 0.025010 |

| Set | Seed | RMSD | Pair MAE | Bond MAE | Overlap (%) |
| --- | --- | --- | --- | --- | --- |
| L4_R2 | 0 | 1.120236 | 0.346337 | 0.133680 | 0.025291 |
| L4_R2 | 1 | 1.178227 | 0.367618 | 0.141396 | 0.006071 |
| L4_R2 | 2 | 1.150928 | 0.358660 | 0.151961 | 0.079008 |

### Validation with fixed weights

| R1 split | Orders | Cases | Dense cases | Sparse cases |
| --- | --- | --- | --- | --- |
| train | 53–128 | 127 | 57 | 70 |
| val | 161–267 | 28 | 0 | 28 |
| test | 45–52 | 34 | 34 | 0 |

Mean R1 recall was 4.167% on validation and 0.000% on test. All validation cases use the sparse branch. All test cases use the dense branch. This split changes both order and representation. It cannot isolate either effect.

Each omission disables one component during validation. No weights change. The full model supplies the test output. The span screen applies to A only. D has no omission series. These comparisons do not predict the result of training a reduced model.

| Set | Setting | RMSD | Agreement | Recall | Overlap (%) |
| --- | --- | --- | --- | --- | --- |
| M4_A | Full | 4.3928 ± 0.0445 | 0.4903 ± 0.0025 | 0.9931 ± 0 | 0.1360 ± 0.0131 |
| M4_A | Omit transport | 4.4214 ± 0.0292 | 0.4897 ± 0.0020 | 0.9931 ± 0 | 0.1345 ± 0.0184 |
| M4_A | Omit condensation | 4.3962 ± 0.0356 | 0.4889 ± 0.0026 | 0.9931 ± 0 | 0.1376 ± 0.0243 |
| M4_A | Omit chirality | 4.3930 ± 0.0445 | 0.4903 ± 0.0025 | 0.9931 ± 0 | 0.1361 ± 0.0131 |
| M4_A | Omit preconditioner | 4.3928 ± 0.0439 | 0.4903 ± 0.0026 | 0.9931 ± 0 | 0.1324 ± 0.0138 |
| M4_A | Omit spans | 6.4317 ± 0.0427 | 0.3242 ± 0.0025 | 0.0584 ± 0.0053 | 0.1488 ± 0.0168 |

| Set | Setting | RMSD | Agreement | Recall | Overlap (%) |
| --- | --- | --- | --- | --- | --- |
| L4_A | Full | 4.3427 ± 0.0399 | 0.4903 ± 0.0007808 | 0.9931 ± 0 | 0.1862 ± 0.0234 |
| L4_A | Omit transport | 4.3409 ± 0.0385 | 0.4901 ± 0.0008099 | 0.9931 ± 0 | 0.1649 ± 0.0102 |
| L4_A | Omit condensation | 4.3516 ± 0.0539 | 0.4891 ± 0.0001447 | 0.9931 ± 0 | 0.2016 ± 0.0093 |
| L4_A | Omit chirality | 4.3429 ± 0.0399 | 0.4903 ± 0.0007735 | 0.9931 ± 0 | 0.1860 ± 0.0232 |
| L4_A | Omit preconditioner | 4.3438 ± 0.0396 | 0.4902 ± 0.0009573 | 0.9931 ± 0 | 0.1812 ± 0.0235 |
| L4_A | Omit spans | 6.5202 ± 0.2131 | 0.3194 ± 0.0071 | 0.0683 ± 0.0190 | 0.1817 ± 0.0351 |

| Set | Setting | RMSD | Agreement | TM score | Recall | Overlap (%) |
| --- | --- | --- | --- | --- | --- | --- |
| L4_R1 | Full | 28.1830 ± 0.4412 | 0.1954 ± 0.0027 | 0.0664 ± 0.0029 | 0.0417 ± 0.0327 | 0.1070 ± 0.0050 |
| L4_R1 | Omit transport | 28.2748 ± 0.2228 | 0.1875 ± 0.0031 | 0.0657 ± 0.0027 | 0.0420 ± 0.0121 | 0.1236 ± 0.0115 |
| L4_R1 | Omit condensation | 28.1325 ± 0.4244 | 0.1960 ± 0.0030 | 0.0669 ± 0.0028 | 0.0428 ± 0.0311 | 0.1153 ± 0.0053 |
| L4_R1 | Omit chirality | 28.2788 ± 0.4063 | 0.1952 ± 0.0027 | 0.0668 ± 0.0027 | 0.0417 ± 0.0327 | 0.1071 ± 0.0051 |
| L4_R1 | Omit preconditioner | 28.1701 ± 0.4387 | 0.1941 ± 0.0031 | 0.0664 ± 0.0029 | 0.0420 ± 0.0316 | 0.1102 ± 0.0116 |

| Set | Setting | RMSD | Pair MAE | Bond MAE | Overlap (%) |
| --- | --- | --- | --- | --- | --- |
| L4_R2 | Full | 1.1534 ± 0.0213 | 0.3658 ± 0.0057 | 0.1381 ± 0.0068 | 0.0313 ± 0.0344 |
| L4_R2 | Omit transport | 1.1665 ± 0.0206 | 0.3642 ± 0.0083 | 0.1371 ± 0.0089 | 0.0239 ± 0.0289 |
| L4_R2 | Omit condensation | 1.1615 ± 0.0243 | 0.3692 ± 0.0066 | 0.1401 ± 0.0068 | 0.0285 ± 0.0197 |
| L4_R2 | Omit chirality | 1.2865 ± 0.0142 | 0.3658 ± 0.0057 | 0.1381 ± 0.0068 | 0.0307 ± 0.0333 |
| L4_R2 | Omit preconditioner | 1.1519 ± 0.0212 | 0.3647 ± 0.0058 | 0.1367 ± 0.0068 | 0.0313 ± 0.0328 |

The A input screen uses correlations between spans of observations. D uses the known projection scale and noise variance. R2 uses all supplied edges and element radii for nonadjacent pairs. R1 uses additional input-derived hypotheses. The methods differ in these priors and in supervision. The comparison measures the complete methods.

## Numerical reproducibility

The primary set uses the first A validation case per order with seed 0. The challenge set uses the second validation case per order with seed 1. Each case has 3 evaluations with identical inputs and initial weights. The primary inputs participated in development. The challenge set tests the locked implementation on separate examples.

Each tensor error equals the maximum absolute difference divided by the maximum absolute M4 Pro reference entry. A zero reference requires exact equality. All discrete index and mask entries must agree. The error for every tensor must be below 1e-05. The output group includes the objective. The derivative group includes all parameter tensors.

Each comparison contains 12 output arrays and 50 parameter derivatives. The repeat test compares bytes within one execution path. Agreement to tolerance across devices does not imply byte equality.

### Primary

| Device | Order | Repeat bytes | Repeat gradient | Output | Tensor | Gradient | Parameter | Indices | Same bytes across devices | Strict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro | 64 | PASS | 0 | — | — | — | — | — | — | reference |
| M4 Pro | 128 | PASS | 0 | — | — | — | — | — | — | reference |
| M4 Pro | 256 | PASS | 0 | — | — | — | — | — | — | reference |
| CPU | 64 | PASS | 0 | 0.000001001 | X | 0.000008672 | views | PASS | no | PASS |
| CPU | 128 | PASS | 0 | 0.0000007021 | chi | 0.000004055 | mix0 | PASS | no | PASS |
| CPU | 256 | PASS | 0 | 0.000001722 | X | 0.000003629 | condensed | PASS | no | PASS |
| L4 | 64 | PASS | 0 | 0.0000007369 | chi | 0.000003393 | condensed | PASS | no | PASS |
| L4 | 128 | PASS | 0 | 0.0000008354 | X | 0.000005427 | screw_bias | PASS | no | PASS |
| L4 | 256 | PASS | 0 | 0.000001249 | logits | 0.000003315 | readout | PASS | no | PASS |
| A100 80 GB | 64 | PASS | 0 | 0.000001040 | chi | 0.000003252 | views | PASS | no | PASS |
| A100 80 GB | 128 | PASS | 0 | 0.0000009036 | X | 0.000005537 | screw_bias | PASS | no | PASS |
| A100 80 GB | 256 | PASS | 0 | 0.000001144 | X | 0.000004548 | w0 | PASS | no | PASS |

### Challenge

| Device | Order | Repeat bytes | Repeat gradient | Output | Tensor | Gradient | Parameter | Indices | Same bytes across devices | Strict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro | 64 | PASS | 0 | — | — | — | — | — | — | reference |
| M4 Pro | 128 | PASS | 0 | — | — | — | — | — | — | reference |
| M4 Pro | 256 | PASS | 0 | — | — | — | — | — | — | reference |
| L4 | 64 | PASS | 0 | 0.0000007400 | chi | 0.000002020 | readout | PASS | no | PASS |
| L4 | 128 | PASS | 0 | 0.000001345 | X | 0.000007097 | screw_bias | PASS | no | PASS |
| L4 | 256 | PASS | 0 | 0.000002348 | logits | 0.000003532 | screw_bias | PASS | no | PASS |
| A100 80 GB | 64 | PASS | 0 | 0.000001113 | X | 0.000003271 | readout | PASS | no | PASS |
| A100 80 GB | 128 | PASS | 0 | 0.000001196 | X | 0.000007389 | screw_bias | PASS | no | PASS |
| A100 80 GB | 256 | PASS | 0 | 0.000001761 | logits | 0.000004550 | screw_bias | PASS | no | PASS |

These measurements concern the stated inputs, implementations and weights. They give no bound for other inputs or trained weights. The shared fixed-point grid loses small terms. Reversal is exact for encoded states when the increments are reproducible and no overflow occurs. The full-range accumulator is an independent control. The real-valued shear proof requires a fixed drive.

## Hardware measurements

The order probes use a single resident input and a coordinate mean-square loss. The optimizer probe includes differentiation and an update. This loss omits the all-pairs supervision in training. Each timing follows a warm-up. The ordinary path includes host dispatch. The CUDA graph path excludes graph capture, input replacement and preparation. Only the full training records measure updates with the task loss.

| Device | Order | Execution | Forward ms | Step ms | Steps | Step peak MiB |
| --- | --- | --- | --- | --- | --- | --- |
| M4 Pro | 20 | Ordinary | 8.63 | 32.45 | 7 | 25.14 |
| M4 Pro | 48 | Ordinary | 14.38 | 34.02 | 7 | 91.11 |
| L4 | 20 | Ordinary | 29.88 | 96.76 | 7 | 78.27 |
| L4 | 20 | Graph | 1.53 | 4.75 | 31 | 174.24 |
| L4 | 48 | Ordinary | 29.60 | 97.96 | 7 | 102.12 |
| L4 | 48 | Graph | 1.77 | 5.94 | 31 | 197.95 |
| A100 80 GB | 20 | Ordinary | 24.45 | 82.17 | 7 | 78.27 |
| A100 80 GB | 20 | Graph | 2.00 | 5.68 | 31 | 174.24 |
| A100 80 GB | 48 | Ordinary | 19.89 | 77.11 | 7 | 102.12 |
| A100 80 GB | 48 | Graph | 2.29 | 7.24 | 31 | 197.95 |

### Saved state and reconstruction

The comparison changes the storage and recomputation policy at a fixed order. A ratio above one indicates a smaller allocation for reconstruction. The peak covers the optimizer probe only.

| Device | Order | Reconstruct MiB | Full tape MiB | Ratio | Reconstruct ms | Full tape ms |
| --- | --- | --- | --- | --- | --- | --- |
| M4 Pro | 256 | 932.66 | 842.25 | 0.903 | 144.60 | 136.66 |
| L4 | 256 | 250.50 | 331.37 | 1.323 | 292.88 | 247.48 |
| A100 80 GB | 256 | 250.50 | 331.38 | 1.323 | 212.53 | 171.25 |

### Scaling

Each slope uses ordinary least squares on log measurements against log order for N ≥ 2,048. The table gives the slope, the coefficient of determination and the number of measured orders. A dash indicates insufficient measurements. Missing steps have no effect on a completed forward measurement.

| Device | Quantity | Slope | R² | Count | Order range |
| --- | --- | --- | --- | --- | --- |
| M4 Pro | Forward α | 1.0098 | 0.9997 | 5 | 2,048–32,768 |
| M4 Pro | Peak β | 0.9727 | 0.9996 | 5 | 2,048–32,768 |
| M4 Pro | Preparation α | 1.0639 | 0.9997 | 5 | 2,048–32,768 |
| M4 Pro | Step α | — | — | — | — |
| M4 Pro | Step peak β | — | — | — | — |
| L4 | Forward α | 0.9980 | 0.9951 | 5 | 2,048–32,768 |
| L4 | Peak β | 0.9744 | 0.9999 | 5 | 2,048–32,768 |
| L4 | Preparation α | 1.1348 | 0.9807 | 5 | 2,048–32,768 |
| L4 | Step α | 1.0460 | 0.9996 | 4 | 2,048–16,384 |
| L4 | Step peak β | 0.9789 | 1.0000 | 4 | 2,048–16,384 |
| A100 80 GB | Forward α | 0.9315 | 0.9951 | 6 | 2,048–65,536 |
| A100 80 GB | Peak β | 0.9796 | 0.9999 | 6 | 2,048–65,536 |
| A100 80 GB | Preparation α | 1.1515 | 0.9943 | 6 | 2,048–65,536 |
| A100 80 GB | Step α | 0.9949 | 0.9987 | 6 | 2,048–65,536 |
| A100 80 GB | Step peak β | 0.9873 | 1.0000 | 6 | 2,048–65,536 |

The local memory limit was 10.5 GB. The MLX cache limit was 2 GB. The watchdog period was 5 ms. The final A100 order had a 65 GB ceiling. A preflight limit means that the step did not start. OOM indicates an allocation failure during the stated phase. The peak columns give allocated memory. The CUDA reserve column gives the allocator reserve during a completed step.

| Device | Order | Prep ms | Forward ms | Peak GB | Step ms | Step peak GB | Reserve GB | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro | 256 | 1.87 | 53.86 | 0.424 | 144.60 | 0.978 | — |  complete |
| M4 Pro | 512 | 4.11 | 99.07 | 0.843 | 242.09 | 1.722 | — |  complete |
| M4 Pro | 1,024 | 7.63 | 194.11 | 0.295 | — | — | — | step preflight limit |
| M4 Pro | 2,048 | 15.83 | 367.60 | 0.419 | — | — | — | step preflight limit |
| M4 Pro | 4,096 | 33.80 | 710.79 | 0.826 | — | — | — | step preflight limit |
| M4 Pro | 8,192 | 67.81 | 1,428.98 | 1.690 | — | — | — | step preflight limit |
| M4 Pro | 16,384 | 141.30 | 2,955.40 | 3.132 | — | — | — | step preflight limit |
| M4 Pro | 32,768 | 309.06 | 5,968.14 | 6.262 | — | — | — | step preflight limit |
| L4 | 256 | 8.01 | 70.06 | 0.116 | 292.88 | 0.263 | 0.333 |  complete |
| L4 | 512 | 15.93 | 75.83 | 0.197 | 353.27 | 0.448 | 0.728 |  complete |
| L4 | 1,024 | 29.33 | 104.86 | 0.281 | 507.88 | 0.810 | 1.177 |  complete |
| L4 | 2,048 | 60.80 | 152.52 | 0.490 | 929.36 | 1.541 | 2.443 |  complete |
| L4 | 4,096 | 184.42 | 254.68 | 0.942 | 1,955.72 | 3.005 | 4.408 |  complete |
| L4 | 8,192 | 251.77 | 521.42 | 1.848 | 3,868.46 | 5.936 | 9.573 |  complete |
| L4 | 16,384 | 685.31 | 1,088.97 | 3.659 | 8,299.68 | 11.794 | 18.975 |  complete |
| L4 | 32,768 | 1,610.65 | 2,344.23 | 7.282 | — | — | — | step OOM |
| A100 80 GB | 256 | 6.18 | 43.01 | 0.116 | 212.53 | 0.263 | 0.333 |  complete |
| A100 80 GB | 512 | 10.58 | 53.16 | 0.197 | 262.57 | 0.448 | 0.730 |  complete |
| A100 80 GB | 1,024 | 22.17 | 80.99 | 0.281 | 362.78 | 0.810 | 1.177 |  complete |
| A100 80 GB | 2,048 | 47.11 | 118.58 | 0.490 | 638.75 | 1.540 | 2.445 |  complete |
| A100 80 GB | 4,096 | 134.20 | 195.34 | 0.942 | 1,305.25 | 3.005 | 4.406 |  complete |
| A100 80 GB | 8,192 | 218.13 | 347.82 | 1.848 | 2,298.63 | 5.936 | 9.571 |  complete |
| A100 80 GB | 16,384 | 569.25 | 682.85 | 3.661 | 4,834.55 | 11.790 | 18.975 |  complete |
| A100 80 GB | 32,768 | 1,337.69 | 1,425.18 | 7.282 | 9,803.63 | 23.518 | 37.843 |  complete |
| A100 80 GB | 65,536 | 2,612.14 | 2,886.71 | 14.531 | 20,505.34 | 47.001 | 59.479 |  complete |

The scaling probes use the archived generated inputs. The controls in `protocol/scaling.json` have separate timing records. The largest completed forward pass gives no guarantee that a full training run fits at that order. The fitted powers describe the measured range only.

## Separate R1 range study

The primary R1 operator has a lower limit of 8.935103 Å for each stored pair at separation at least 12. The required distance is below 8 Å. An intermediate distance cannot represent a positive pair under this map. The final coordinates can still produce values below the threshold. This algebraic limit does not explain every error in the coordinate output.

The secondary run changes the contracting branch of the long-range distance response. The value and first derivative at zero remain unchanged. The model size, data, seeds, clock, selection rule and test score remain fixed. The correction was specified after inspection of the first results. It reuses the same test split. It supplies an exploratory comparison with no independent confirmation. The main tables and figures retain the primary results.

The separate SHA-256 lock is `67e66d920b5f105d6570f3a61e7ca6b6838b7f67a9612659b851d101cad6733f`. Each of the 3 checked paths passed 78 tests. The [plan](range_study/plan.json) specifies the comparison. The [derivation](MATHEMATICS.md) gives the bound.

| Measure | Primary | Range change | Mean change |
| --- | --- | --- | --- |
| RMSD (Å) | 15.6417 ± 0.1600 | 16.3640 ± 0.3342 | 0.7223 |
| Agreement | 0.3480 ± 0.0005896 | 0.3556 ± 0.0292 | 0.0076 |
| TM score | 0.0455 ± 0.0020 | 0.0448 ± 0.0047 | -0.0007029 |
| Overlap (%) | 0.0574 ± 0.0360 | 0.0895 ± 0.0192 | 0.0322 |
| Recall | 0 ± 0 | 0 ± 0 | 0 |
| Precision | 0 ± 0 | 0 ± 0 | 0 |
| Calls | 428.6667 ± 147.1133 | 615.6667 ± 194.8777 | 187.0000 |
| Hits | 0 ± 0 | 0 ± 0 | 0 |
| Training step (ms) | 246.7965 ± 37.5340 | 245.3140 ± 24.4001 | -1.4826 |
| Prediction (ms) | 44.1604 ± 19.0883 | 42.0020 ± 11.8364 | -2.1584 |
| Training peak (MiB) | 245.7376 ± 3.6643 | 245.5737 ± 3.1925 | -0.1639 |

The official decision uses distances from the final coordinates only. The count of positives is constant across seeds. The expected number of hits uses the same conditional uniform control as the primary run.

| Seed | Positives | Predicted | Hits | False positive | Precision | Recall | Expected hits | Probability of zero |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 52 | 799 | 0 | 799 | 0 | 0 | 1.293 | 0.2682 |
| 1 | 52 | 637 | 0 | 637 | 0 | 0 | 0.962 | 0.3776 |
| 2 | 52 | 411 | 0 | 411 | 0 | 0 | 1.120 | 0.3208 |

### Support and ranking diagnostics

The metric row uses the average of available directed lengths for each unordered pair. The score row uses the mean available proposal score and a zero threshold. The coordinate row uses the official test threshold. The ranked list retains up to N eligible entries per case. A higher proposal score or a shorter length has priority. Ties use index order. These lists do not alter any output.

| Split | Seed | Quantity | Represented | Represented positives | Calls | Hits | Ranked | Ranked hits | Ranked precision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| validation | 0 | metric | 116,853 | 290 | 0 | 0 | 5,360 | 22 | 0.004104 |
| validation | 0 | score | 33,066 | 105 | 1,917 | 35 | 5,360 | 45 | 0.008396 |
| validation | 0 | coordinates | 466,719 | 1,168 | 9,713 | 44 | 5,360 | 30 | 0.005597 |
| validation | 1 | metric | 117,867 | 287 | 0 | 0 | 5,360 | 20 | 0.003731 |
| validation | 1 | score | 32,232 | 129 | 2,931 | 32 | 5,360 | 46 | 0.008582 |
| validation | 1 | coordinates | 466,719 | 1,168 | 11,303 | 25 | 5,360 | 11 | 0.002052 |
| validation | 2 | metric | 116,173 | 257 | 0 | 0 | 5,360 | 15 | 0.002799 |
| validation | 2 | score | 33,884 | 103 | 1,237 | 2 | 5,360 | 39 | 0.007276 |
| validation | 2 | coordinates | 466,719 | 1,168 | 8,727 | 62 | 5,360 | 40 | 0.007463 |
| test | 0 | metric | 25,443 | 52 | 0 | 0 | 1,705 | 0 | 0 |
| test | 0 | score | 25,443 | 52 | 2,894 | 0 | 1,705 | 0 | 0 |
| test | 0 | coordinates | 25,443 | 52 | 799 | 0 | 1,705 | 0 | 0 |
| test | 1 | metric | 25,443 | 52 | 0 | 0 | 1,705 | 0 | 0 |
| test | 1 | score | 25,443 | 52 | 3,298 | 0 | 1,705 | 0 | 0 |
| test | 1 | coordinates | 25,443 | 52 | 637 | 0 | 1,705 | 0 | 0 |
| test | 2 | metric | 25,443 | 52 | 0 | 0 | 1,705 | 0 | 0 |
| test | 2 | score | 25,443 | 52 | 1,643 | 0 | 1,705 | 0 | 0 |
| test | 2 | coordinates | 25,443 | 52 | 411 | 0 | 1,705 | 0 | 0 |

The score table included all 52 positive pairs in every test run. None entered the ranked subset. Missing candidate support cannot explain this result. The ordering of the available candidates failed to recover the positives.

The corrected map can represent a value below 8 Å. No fitted test entry reached this interval. All final calls arose after coordinate recovery.

The smallest represented test length was 10.15806 Å. The mean recall comparison with the primary implementation was FAIL. A higher recall alone cannot establish predictive utility. The number of false positives and the positive fraction also apply.

## Separate comparison after training

A separate M4 Pro fit used seed 0 on A for 600.01 training seconds. The validation rule selected update 4,211 of 5,645. The selected validation agreement was 0.489752. This fit supplied the [bundled checkpoint](example/weights.npz). It supplied no held-out score.

The file SHA-256 digest is `df898da67c7fa60d44a65c07a279a75f14d8e3aa0375e68b7386c61bef3665ec`. All paths use this one checkpoint with both sets of validation inputs. The input index changes between sets. The parameter initialization seed does not change. The same strict tolerances and byte comparisons apply.

The CUDA comparisons passed 12 of 12 cases. The maximum CUDA output error was 0.000004946. The maximum CUDA gradient error was 0.000008212. The CPU comparison passed 5 of 6 cases.

| Inputs | Device | Order | Repeat bytes | Output | Gradient | Worst parameter | Indices | Strict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| parity | M4 Pro | 64 | PASS | — | — | — | — | reference |
| parity | M4 Pro | 128 | PASS | — | — | — | — | reference |
| parity | M4 Pro | 256 | PASS | — | — | — | — | reference |
| parity | CPU | 64 | PASS | 0.000003760 | 0.00001364 | readout | PASS | FAIL |
| parity | CPU | 128 | PASS | 0.000002722 | 0.000007539 | b3 | PASS | PASS |
| parity | CPU | 256 | PASS | 0.000003744 | 0.000002946 | right | PASS | PASS |
| parity | L4 | 64 | PASS | 0.000004700 | 0.000008212 | readout | PASS | PASS |
| parity | L4 | 128 | PASS | 0.000002432 | 0.000007666 | screw | PASS | PASS |
| parity | L4 | 256 | PASS | 0.000003339 | 0.000002179 | pair_input | PASS | PASS |
| parity | A100 80 GB | 64 | PASS | 0.000003760 | 0.000005054 | readout | PASS | PASS |
| parity | A100 80 GB | 128 | PASS | 0.000002895 | 0.000005081 | site_out3 | PASS | PASS |
| parity | A100 80 GB | 256 | PASS | 0.000004627 | 0.000001586 | metric_bias | PASS | PASS |
| challenge | M4 Pro | 64 | PASS | — | — | — | — | reference |
| challenge | M4 Pro | 128 | PASS | — | — | — | — | reference |
| challenge | M4 Pro | 256 | PASS | — | — | — | — | reference |
| challenge | CPU | 64 | PASS | 0.000007534 | 0.000002309 | phi | PASS | PASS |
| challenge | CPU | 128 | PASS | 0.000002858 | 0.000006880 | readout_bias | PASS | PASS |
| challenge | CPU | 256 | PASS | 0.000002972 | 0.000003158 | pair_input | PASS | PASS |
| challenge | L4 | 64 | PASS | 0.000004831 | 0.000002166 | psi | PASS | PASS |
| challenge | L4 | 128 | PASS | 0.000002858 | 0.000002415 | phi | PASS | PASS |
| challenge | L4 | 256 | PASS | 0.000002630 | 0.000004233 | readout | PASS | PASS |
| challenge | A100 80 GB | 64 | PASS | 0.000004946 | 0.000001938 | psi | PASS | PASS |
| challenge | A100 80 GB | 128 | PASS | 0.000002964 | 0.000004493 | readout_bias | PASS | PASS |
| challenge | A100 80 GB | 256 | PASS | 0.000002650 | 0.000003034 | site_out1 | PASS | PASS |

### Failed fitted comparisons

| Inputs | Device | Order | Output arrays | Derivative arrays |
| --- | --- | --- | --- | --- |
| parity | CPU | 64 | — | readout |

The initialized comparison cannot certify all trained parameters. The failed cases retain their original numerical limit. The record contains the discrepancy for every array.

The source, input hashes, measurement order and parameter digests are recorded in `example/fit.json`, `example/lock/before.sha256` and the `results/locked-fit-*` directories.

## Full-exponent correction

The smallest positive FP32 input has bit pattern 1. The common exponent was -148. At 30 bits the required code was 536,870,912. The benchmarked CPU path produced 128. Its decoded bit pattern was 0. The shift bound was too small for blocks of subnormal values. The reversible state sets a lower limit on the exponent. The reduction of unrestricted input blocks has no such limit.

Version 0.1.1 passed 82 Metal tests and failed 1. The scalar input had no array index. The kernel could not compile for the scalar sum. The [failed run](precision/attempt/tests_metal.json) and its source manifest remain available. The next revision passes a one-element array to the kernel and restores the scalar shape.

Version 0.1.2 uses the full shift range. It constructs small output values from their bit fields. The separate implementation lock is `45e7d06311029df69976cf600ddf5c9c95c8f89ac64d497d9b54d5beb329b737`. This check followed the benchmark runs. All training scores and performance charts refer to the first implementation. There is no timing claim for the revision.

| Version | Execution | Integer code | Output bits | Least input | Revision tests |
| --- | --- | --- | --- | --- | --- |
| Original | M4/cpu | 128 | 0 | FAIL | — |
| Original | M4/mlx | 128 | 0 | FAIL | — |
| Original | M4/metal | 128 | 0 | FAIL | — |
| Revised | M4/cpu | 536,870,912 | 1 | PASS | 85 |
| Revised | M4/mlx | 536,870,912 | 1 | PASS | 85 |
| Revised | M4/metal | 536,870,912 | 1 | PASS | 85 |
| Revised | L4/cuda | 536,870,912 | 1 | PASS | 85 |
| Revised | A100/cuda | 536,870,912 | 1 | PASS | 85 |

The new tests cover all 16,777,214 nonzero subnormal bit patterns on each execution path. Each group uses one leading-bit position. Other controls use mixed exponents, ties, signed cancellation, repeated indices and a carry into the smallest normal number. The [test code](precision/test_grid.py) uses a separate integer calculation.

### Replay against the original Metal arrays

Both input groups use the same stored validation examples. The replay compares every saved output and every parameter derivative. Each comparison uses the original weight digest. The exact column counts matches to all reference bytes. The repeat column counts cases with equal bytes within an execution path. The last column counts cases that met the original relative limits and the discrete equality checks.

| Weights | Device | Cases | Exact | Repeat | Max output | Max derivative | Strict passes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Initial | M4 Pro | 6 | 6 | 6 | 0 | 0 | 6 |
| Initial | CPU | 6 | 0 | 6 | 0.000001722 | 0.000008672 | 6 |
| Initial | L4 | 6 | 0 | 6 | 0.000002348 | 0.000007097 | 6 |
| Initial | A100 80 GB | 6 | 0 | 6 | 0.000001761 | 0.000007389 | 6 |
| Fitted | M4 Pro | 6 | 6 | 6 | 0 | 0 | 6 |
| Fitted | CPU | 6 | 0 | 6 | 0.000007534 | 0.00001364 | 5 |
| Fitted | L4 | 6 | 0 | 6 | 0.000004831 | 0.000008212 | 6 |
| Fitted | A100 80 GB | 6 | 0 | 6 | 0.000004946 | 0.000005081 | 6 |

| Input set | Device | Order | Repeat | Failed outputs | Failed derivatives |
| --- | --- | --- | --- | --- | --- |
| fit_parity | CPU | 64 | PASS | — | readout |

[Input digests](precision/release/inputs.json) · [Local measurements](results/locked-grid-m4/plan.json) · [L4 plan](precision/locked-grid-l4.json) · [A100 plan](precision/locked-grid-a100.json) · [Export and replay](README.md#use-the-full-exponent-revision)

### Installed package

The [wheel](dist/omega_net_geometry-0.1.2-py3-none-any.whl) has SHA-256 digest `7c693ede987770d220b40a4cf57816172368b773799aa8e8a8a438b2c34f55aa`. The prediction command used the fitted weights and the observations without target coordinates. Each input used both a named case and an independent file. The JSON and CSV outputs agreed at FP32. The command rejected a nonfinite input and an existing output filename.

The table compares the installed package with the saved Metal coordinates. An identical case has the same coordinate bytes as its reference. These checks cover prediction only. The fitted derivative test retains its separate result.

| Path | Cases | Identical cases | Max. relative error | Strict limit | Result |
| --- | --- | --- | --- | --- | --- |
| [PyTorch CPU](results/installed/cpu.json) | 6 | 0 | 0.0000005291 | 0.00001000 | PASS |
| [MLX CPU](results/installed/mlx.json) | 6 | 0 | 0.0000005291 | 0.00001000 | PASS |
| [MLX Metal](results/installed/metal.json) | 6 | 6 | 0 | 0.00001000 | PASS |

## Cost and resource record

The original expenditure was USD 5.21316850. The additional posted cost was USD 1.89320357. The combined posted cost was USD 7.10637207 under the USD 12.00 limit. The public allocation used USD 1.12572860 under the USD 5.00 sublimit.

All 38 application charges reconciled with the resource records. The container count after each job was 0. The last check was at 2026-12-19T00:05:39.962074+00:00.

The table lists the new applications in execution order. Worker time excludes client preparation and retrieval. The ledger includes the earlier applications, resource lines and identifiers. Development failures remain in the record.

| Application | Device | Worker s | Limit s | USD | Containers after | Status |
| --- | --- | --- | --- | --- | --- | --- |
| initial-l4 | L4 | 11.27 | 260 | 0.00594216 | 0 | completed-with-errors |
| aligned-l4 | L4 | 20.09 | 260 | 0.00778941 | 0 | completed |
| tiles-l4 | L4 | 54.61 | 330 | 0.01647484 | 0 | completed |
| fused-l4 | L4 | 76.05 | 390 | 0.02099530 | 0 | completed |
| bounded-l4 | L4 | 68.05 | 330 | 0.01912906 | 0 | completed |
| pcr-l4 | L4 | 78.10 | 390 | 0.02068008 | 0 | completed |
| sites-l4 | L4 | 74.06 | 390 | 0.02016368 | 0 | completed |
| landmark-l4 | L4 | 77.69 | 390 | 0.02282964 | 0 | completed |
| stream-l4 | L4 | 27.90 | 520 | 0.00723796 | 0 | completed-with-errors |
| replay-l4 | L4 | 149.82 | 520 | 0.03981112 | 0 | completed |
| volume-l4 | L4 | 88.12 | 550 | 0.02396424 | 0 | completed-with-errors |
| implicit-l4 | L4 | 34.00 | 465 | 0.00878895 | 0 | completed-with-errors |
| masks-l4 | L4 | 119.11 | 465 | 0.03305593 | 0 | completed |
| kernels-l4 | L4 | 34.77 | 525 | 0.00930592 | 0 | completed-with-errors |
| gauge-l4 | L4 | 186.22 | 525 | 0.04911716 | 0 | completed |
| regen-l4 | L4 | 126.84 | 480 | 0.03360575 | 0 | completed |
| dense-l4 | L4 | 81.42 | 330 | 0.02259758 | 0 | completed |
| locked-l4 | L4 | 221.48 | 1,350 | 0.05738722 | 0 | completed |
| locked-a100 | A100-80GB | 245.20 | 1,550 | 0.20324384 | 0 | completed |
| locked-public-l4 | L4 | 814.72 | 1,590 | 0.21212804 | 0 | completed |
| locked-ad-l4 | L4 | 3,399.88 | 4,700 | 0.87941712 | 0 | completed |
| locked-range-l4 | L4 | 318.12 | 1,020 | 0.08379242 | 0 | completed |
| locked-fit-l4 | L4 | 35.69 | 240 | 0.01034101 | 0 | completed |
| locked-fit-a100 | A100-80GB | 20.35 | 240 | 0.01894052 | 0 | completed |
| locked-grid-l4 | L4 | 91.61 | 560 | 0.02485651 | 0 | completed |
| locked-grid-a100 | A100-80GB | 50.32 | 560 | 0.04160811 | 0 | completed |

## KBC-Net reference checks

These checks belong to the earlier KBC-Net evaluation. The locked comparison uses the later symmetric reference runs. In particular, the reference for the original A decisions differs from the later Dense runs.

The original FP32 threshold was 0.0001 for both forward and gradient errors. The CUDA suite passed 13/13 invariants. The approved revision requires pair error below 0.0002, coordinate and full distance error below 0.005, and disclosure of the cross-device and repeated MLX derivatives.

| Order | Pair max | Coordinate / distance max | Pivot inverse | Gradient max | MLX repeats | Largest witness bound | Original | Revised |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 64 | 0.00004947 | 0.0013270 | 0.0011398 | 0.0233574 | 0.0080376, 0.0058426, 0.0092602 | 0.0046087 | FAIL | PASS |
| 128 | 0.00003649 | 0.0027678 | 0.0009931 | 0.0641054 | 0.0087240, 0.0136466, 0.0053475 | 0.0067771 | FAIL | PASS |
| 256 | 0.0001410 | 0.0036209 | 0.0009005 | 0.2020525 | 0.0092777, 0.0037974, 0.0074035 | 0.0046373 | FAIL | PASS |

The solver control holds the pair inputs fixed. Rounding in the FP32 pivot inverse changes the resulting coordinates. The original derivative tolerance is smaller than the observed repeat discrepancy. For two reference arrays the norm of their difference divided by the sum of their norms bounds the common relative error from below. The witness rules out a simultaneous match to both recorded references at the original threshold. It gives no universal impossibility result for FP32 arithmetic. The revision does not certify gradient equality.

### Original KBC-Net decisions · 22 PASS · 2 FAIL

| ID | Criterion | Required | Recorded | Verdict |
| --- | --- | --- | --- | --- |
| I1 | Cross factorisation and triangle products against dense products, p = N = 32 | < 1e-05 | 3.16e-06 | PASS |
| I2 | Exact residual on every active edge | < 1e-06 | 2.38e-07 | PASS |
| I3 | Segment-pair SNR kept by r_s = 32 sample modes, time at N = 32,768 | > 90%, < 5 ms | 112%, 4.51 ms | PASS |
| I4 | Krein operator against D^2, spectral start, Kabsch RMSD | < 1e-06, < 0.001 | 8.19e-08, 2.47e-07 | PASS |
| I5 | Stress decrease, SE(3) equivariance, Cayley-Menger rank, triangle inequality | strict, < 1e-05, < 1e-06, 0 of ≥ 2,000,000 | strict, 2.24e-07, 9.51e-16, 0 of 2,097,152 | PASS |
| I6 | NumPy calls and host transfers in forward, CPU-stream uses in source | 0, 0 | 0, 0 | PASS |
| I7 | Finite, non-zero gradients, 6 variants | 0 bad tensors | 0 of 2104 | PASS |
| A1 | RMSD below Dense (3-seed mean) | < 4.50761 | 4.50965 ± 0.06002 | FAIL |
| A2 | Distance agreement above Dense (3-seed mean) | > 0.447 | 0.495 ± 0.001 | PASS |
| A3 | Near-pair recovery (3-seed mean) | > 0.9 | 0.99 ± 0.01 | PASS |
| A4 | Overlap rate (3-seed mean) | < 0.3% | 0.000057 ± 0.000050% | PASS |
| A5 | Inference latency at N = 256 below Dense | < 193.3 ms | 76.7 ± 4.4 ms | PASS |
| A6 | Peak training memory below Dense | < 2.85 GiB | 2.93 ± 0.00 GiB | FAIL |
| B1 | KBC-Full agreement above KBC-NoCondense (seed 0) | Δ > 0 | 0.494683 vs 0.492526, Δ +0.002157 (\|Δ\| < 0.03) | PASS |
| B2 | KBC-Full agreement above KBC-NoTriAtt (seed 0) | Δ > 0 | 0.494683 vs 0.493053, Δ +0.001630 (\|Δ\| < 0.03) | PASS |
| B3 | KBC-Full agreement above KBC-NoSMACOF (seed 0) | Δ > 0 | 0.494683 vs 0.475590, Δ +0.019093 (\|Δ\| < 0.03) | PASS |
| B4 | KBC-Full agreement above KBC-NoKreinMDS (seed 0) | Δ > 0 | 0.494683 vs 0.493621, Δ +0.001062 (\|Δ\| < 0.03) | PASS |
| B5 | KBC-Full agreement above KBC-NoSparse (seed 0) | Δ > 0 | 0.494683 vs 0.479519, Δ +0.015164 (\|Δ\| < 0.03) | PASS |
| C1 | Forward time exponent, N ≥ 2,048 through 32,768 | α ≤ 1.15 | α = 1.05 | PASS |
| C2 | Peak memory exponent, N = 32,768 inside the limit | β ≤ 1.05, < 10.5 GiB | β = 0.68, 6.17 GiB | PASS |
| C3 | Preprocessing time exponent | α ≤ 1.15 | α = 0.99 | PASS |
| D1 | Falsifier · squared-distance error at or above the output rank bound | ≥ 0.179 | 0.383 | PASS |
| D2 | Falsifier · distance error ≤ 1.25 × SMACOF | ≤ 0.2773 | 0.2402 (ratio 1.08) | PASS |
| D3 | Falsifier · distance error below Dense after MDS | < 0.421 | 0.240 | PASS |

## Provenance

The data tables use `results/omega_summary.json`, `results/certificate.json` and `results/omega_decisions.json`. The reference tables use `protocol/benchmarks.json`, `protocol/kbc_parity.json` and `protocol/kbc_summary.json`. The decision rules use `protocol/acceptance.json` and `protocol/design.json`. The split record is `protocol/public.json`. The detailed charges are in `results/modal_ledger.json`.

[Mathematical specification](MATHEMATICS.md) · [Research record](research.md) · [Reproduction](README.md)

## Figures

**Generated tests** · [Light PNG](figures/omega_benchmark_light.png) · [Dark PNG](figures/omega_benchmark_dark.png) · [Vector PDF](figures/omega_benchmark_light.pdf)

**Public structures** · [Light PNG](figures/omega_public_light.png) · [Dark PNG](figures/omega_public_dark.png) · [Vector PDF](figures/omega_public_light.pdf)

**Scaling** · [Light PNG](figures/omega_scaling_light.png) · [Dark PNG](figures/omega_scaling_dark.png) · [Vector PDF](figures/omega_scaling_light.pdf)

**Systems and derivatives** · [Light PNG](figures/omega_systems_light.png) · [Dark PNG](figures/omega_systems_dark.png) · [Vector PDF](figures/omega_systems_light.pdf)
