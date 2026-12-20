# Θ-Net on Apple M4 Pro

(c) 2026 Vlad-Andrei Pomirleanu

## Main results

The decision table has **55 PASS** and **13 FAIL**. It includes dependent decisions and earlier targets. These decisions are not independent experiments.

**Failed checks** include `a_prior`, `R1_hits`, `R1_excess`, `R1_grouped_hits`, `R1_grouped_excess`, `R1_rmsd`, `R1_rmsd_rank`, `R1_agreement`, `R1_agreement_rank`, `R1_mirror`, `scratch_best_hits`, `R2_rmsd_rank`, `R2_bond_rank`.

A has mean RMSD 4.266102 ± 0.011969 and agreement 0.483219 ± 0.002808. The RMSD rank is 1 of 11. D has mean relative distance error 0.2320219 ± 0.0001752. The distance rank is 1 of 11. The unified accuracy decision is PASS. The joint first-rank decision is PASS.

R1 has 0 grouped hits in 69 calls. The uniform expectation is 0.205. The grouped F1 is 0.00000. The entry calculation gives 0 hits in 205 calls against 0.742 expected. The mean reflection fraction is 45.10%.

R1-Scratch has 30 grouped hits in 3,628 calls. The uniform expectation is 8.395. The grouped F1 is 0.01206. The entry calculation gives 30 hits in 3,638 calls against 8.411 expected. The mean reflection fraction is 26.09%.

R2 has mean proper RMSD 1.17932 ± 0.00493 Å and bond MAE 0.014616 ± 0.000533 Å.

At N = 32,768, the median forward time is 641.896 ms. The median full update takes 2,404.331 ms. Peak step allocation is 8.2307 GB. The combined process limit uses a separate monitor.

The local schedule completed 23 isolated processes. Remote cost was USD 0.00. The loader required the enrolled source table before any held-out record could be decoded. The SHA-256 digest of that table is `032786fef8f99c27d76af89895498ebcd0db8833601cc10cac75e506ee90b265`.

The tables use unrounded inputs for ranks and comparisons. A dash marks an undefined rate or an absent measurement. The term ± gives the sample standard deviation over seeds. Contact counts pool the indicated seeds.

## Registered decisions

| Key | Quantity | Observed | Test | Limit | Decision |
| --- | --- | --- | --- | --- | --- |
| parameters_low | Neural parameter count | 749,184 | ≥ | 740,000 | PASS |
| parameters_high | Count with calibration scalars | 749,245 | ≤ | 765,000 | PASS |
| tests | Complete test suite | 675 | ≥ | 570 | PASS |
| output | Maximum relative output error | 5.861042108e-06 | < | 1e-05 | PASS |
| gradient | Maximum relative gradient error | 4.704810971e-06 | < | 1e-05 | PASS |
| repeat | Nonidentical repeats | 0 | = | 0 | PASS |
| updates | Multitask fitted updates | 160 | ≥ | 150 | PASS |
| cross | Backend pairs | 72 | ≥ | 36 | PASS |
| patterns | Subnormal words per backend | 16,777,214 | = | 16,777,214 | PASS |
| subnormal | Subnormal bit errors | 0 | = | 0 | PASS |
| targets | Target perturbations per backend | 15 | = | 15 | PASS |
| changes | Changed preprocessing and prediction bits | 0 | = | 0 | PASS |
| rank | Minimum mode rank | 64 | ≥ | 32 | PASS |
| patch | Planted patch size | 4 | = | 4 | PASS |
| patch_max | Planted maximum distance (Å) | 6.413917278 | < | 7.5 | PASS |
| capacity | Capped dense-reference error | 4.657739384e-08 | < | 1e-06 | PASS |
| partition | Partition worst per-input median (ms) | 0.628833 | < | 3 | PASS |
| modes | Mode field worst per-input median (ms) | 0.861459 | < | 2 | PASS |
| a_rmsd | A RMSD, previous threshold | 4.266101746 | < | 4.42 | PASS |
| a_vs | A RMSD, reference threshold | 4.266101746 | < | 4.419874 | PASS |
| a_design | A RMSD, design target | 4.266101746 | < | 4.4 | PASS |
| a_rank | A RMSD rank | 1 | = | 1 | PASS |
| a_agree | A agreement | 0.4832189459 | > | 0.48 | PASS |
| a_prior | A agreement, earlier target | 0.4832189459 | ≥ | 0.485 | FAIL |
| a_joint | A joint target | 3 | = | 3 | PASS |
| d_violations | D squared-distance floor violations | 0 | = | 0 | PASS |
| d_lower | D distance error, lower reference | 0.232021913 | > | 0.175 | PASS |
| d_distance | D distance error, ceiling | 0.232021913 | < | 0.24 | PASS |
| d_design | D distance error, design | 0.232021913 | < | 0.236 | PASS |
| d_early | D distance error, earlier target | 0.232021913 | ≤ | 0.2335 | PASS |
| d_best | D distance error, preceding threshold | 0.232021913 | < | 0.232112 | PASS |
| d_rank | D distance rank | 1 | = | 1 | PASS |
| d_top | D top two | 1 | ≤ | 2 | PASS |
| joint | Unified accuracy | 3 | = | 3 | PASS |
| first | Both leading mean errors | 2 | = | 2 | PASS |
| R1_hits | Entry R1 hits | 0 | ≥ | 1 | FAIL |
| R1_excess | Entry R1 hits above uniform | 0 | > | 0.741896162 | FAIL |
| R1_grouped_hits | Grouped R1 hits | 0 | ≥ | 1 | FAIL |
| R1_grouped_excess | Grouped R1 hits above uniform | 0 | > | 0.2049718574 | FAIL |
| R1_rmsd | R1 RMSD (Å) | 16.02969672 | ≤ | 15.44 | FAIL |
| R1_rmsd_rank | R1 RMSD (Å) rank | 3 | = | 1 | FAIL |
| R1_agreement | R1 agreement | 0.460823805 | ≥ | 0.48 | FAIL |
| R1_agreement_rank | R1 agreement rank | 2 | = | 1 | FAIL |
| R1_mirror | R1 reflection fraction | 0.4509803922 | ≤ | 0.2 | FAIL |
| Scratch_mirror | Scratch reflection fraction | 0.2608695652 | < | 0.35 | PASS |
| scratch_hits | Grouped Scratch hits against uniform | 30 | > | 8.395490695 | PASS |
| scratch_best_hits | Grouped Scratch hits against best reference | 30 | > | 65 | FAIL |
| scratch_f1 | Grouped Scratch F1 against uniform | 0.01206030151 | > | 0.003375071636 | PASS |
| scratch_best_f1 | Grouped Scratch F1 against best reference | 0.01206030151 | > | 0.005133672946 | PASS |
| R2_rmsd | R2 RMSD (Å) | 1.179317435 | ≤ | 1.185 | PASS |
| R2_rmsd_rank | R2 RMSD rank | 2 | = | 1 | FAIL |
| R2_bond | R2 bond MAE (Å) | 0.01461558264 | ≤ | 0.016 | PASS |
| R2_bond_rank | R2 bond MAE rank | 2 | = | 1 | FAIL |
| forward_ms | Forward (ms) | 641.896209 | < | 1100 | PASS |
| forward_early | Forward, earlier target (ms) | 641.896209 | < | 900 | PASS |
| forward_goal | Forward, design goal (ms) | 641.896209 | < | 850 | PASS |
| step | Optimizer step (ms) | 2404.331167 | < | 3000 | PASS |
| peak | Peak optimizer memory (GB) | 8.230651121 | < | 9.5 | PASS |
| peak_early | Peak optimizer memory, earlier target (GB) | 8.230651121 | < | 8.5 | PASS |
| slope_ms | Forward time exponent | 1.008090802 | ≤ | 1.08 | PASS |
| slope_step_ms | Optimizer time exponent | 0.982890756 | ≤ | 1.08 | PASS |
| jobs | Isolated measured jobs | 23 | = | 23 | PASS |
| negative | In-memory corruption rejections | 105 | ≥ | 70 | PASS |
| restore | Restored model states | 15 | = | 15 | PASS |
| delta | Changed restored coordinate arrays | 0 | = | 0 | PASS |
| charge | Remote charges (USD) | 0 | = | 0 | PASS |
| blocked | Attempts to use external services | 0 | = | 0 | PASS |
| watchdog | Combined high water (GB) | 9.352393416 | ≤ | 10.5 | PASS |

For a joint decision, the observation is the number of satisfied conditions. `a_joint` requires `a_design`, `a_rank`, `a_agree`. `joint` requires `a_joint`, `d_design`, `d_violations`. `first` requires `a_rank`, `d_rank`.

The earlier thresholds remain visible. A threshold decision is separate from the rank against actual unrounded historical means.

## Protocol and provenance

Training and validation used separate loader views. Each digest fixes the archive layout. Only the eligible frames were decoded during development. The source table also covers the deployment criteria, mathematical notes and qualification evidence. The comparison imports the historical states through two release tables. No historical timing was imputed.

| Release | SHA-256 of release table |
| --- | --- |
| sigma-net | `b3b8a0c799bd621e1c27b272b13e3032e47c2b8269f1696a90ff9f9a775c2bda` |
| xi-net | `40c3383529c4e8bc151735f132204ad8fa131842c8a4bd5df93cf59311b246da` |

The A and D lineage uses `xi-net/results/measurements.json`. The next generation and the four public controls use `sigma-net/results/locked/`. All local comparator scores on the public tasks were recomputed from registered coordinate arrays. A historical rank uses the available seeds. The table identifies single-seed comparisons.

| Task | Partition | Entries | Input digests | Minimum N | Maximum N |
| --- | --- | --- | --- | --- | --- |
| A | train | 190 | 190 | 64 | 256 |
| A | val | 48 | 48 | 64 | 256 |
| A | test | 72 | 72 | 64 | 256 |
| D | train | 128 | 128 | 64 | 128 |
| D | val | 24 | 24 | 64 | 128 |
| D | test | 32 | 32 | 64 | 128 |
| R1 | train | 127 | 74 | 53 | 128 |
| R1 | val | 28 | 14 | 161 | 267 |
| R1 | test | 34 | 9 | 45 | 52 |
| R1-Scratch | train | 34 | 30 | 54 | 128 |
| R1-Scratch | val | 29 | 8 | 47 | 186 |
| R1-Scratch | test | 23 | 21 | 42 | 267 |
| R2 | train | 2000 | 2000 | 16 | 22 |
| R2 | val | 300 | 300 | 16 | 22 |
| R2 | test | 500 | 500 | 16 | 24 |

R1 uses the archived PDB RNA observations. R1-Scratch uses the registered stratified split. The sequence models read the four observed symbols. No alignment of related sequences enters a prediction. R2 uses the registered QM9 connectivity and attributes. Score reporting uses proper rotation on the public tasks. A uses the historical unrestricted alignment.

R1 pairwise split checks use the registered global-alignment convention. The R2 splits have no common identifier, scaffold or canonical string. The Scratch audit checks exclusions and the original sequence groups.

| R1 split pair | Maximum identity | Identical | Aligned |
| --- | --- | --- | --- |
| train_val | 39.13% | 63 | 161 |
| train_test | 39.73% | 29 | 73 |
| val_test | 23.60% | 38 | 161 |

The trainable model has 749,184 scalars. A conservative count of 749,245 includes all registered numeric controls. The additional count includes 6 kernel, 9 log prior, 38 numeric controls, 5 prevalence, 3 radius. The control count also includes fixed dimensions. It overstates the number of fitted degrees of freedom.

The local clock includes conversion, the loss, reverse propagation, gradient clipping, Adam, the moving average and synchronization. It excludes preparation, validation and reporting. The clock stops at the first whole update that reaches the budget. The first best moving average determines the checkpoint. Agreement is maximized on A and the two sequence tasks. D minimizes distance error. R2 minimizes pair MAE.

| Task | Seed | Budget (s) | Measured (s) | Updates | Selected | Validation score | Validation RMSD | Mean step (ms) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 600 | 600.001 | 23,636 | 3,498 | 0.492810 | 4.17924 | 25.385 |
| A | 1 | 600 | 600.001 | 23,962 | 3,544 | 0.489105 | 4.21532 | 25.040 |
| A | 2 | 600 | 600.003 | 23,738 | 3,620 | 0.488545 | 4.20026 | 25.276 |
| D | 0 | 300 | 300.001 | 23,379 | 7,037 | 0.232716 | — | 12.832 |
| D | 1 | 300 | 300.003 | 23,926 | 7,145 | 0.233087 | — | 12.539 |
| D | 2 | 300 | 300.015 | 23,835 | 7,178 | 0.233090 | — | 12.587 |
| R1 | 0 | 60 | 60.035 | 1,753 | 586 | 0.376118 | 25.85516 | 34.247 |
| R1 | 1 | 60 | 60.021 | 1,752 | 1,164 | 0.375118 | 25.70181 | 34.258 |
| R1 | 2 | 60 | 60.027 | 1,768 | 592 | 0.376800 | 25.71088 | 33.952 |
| R1-Scratch | 0 | 60 | 60.022 | 1,687 | 558 | 0.411220 | 21.22721 | 35.579 |
| R1-Scratch | 1 | 60 | 60.023 | 1,714 | 1,137 | 0.412709 | 21.05563 | 35.019 |
| R1-Scratch | 2 | 60 | 60.012 | 1,716 | 572 | 0.408027 | 21.20318 | 34.972 |
| R2 | 0 | 60 | 60.010 | 5,310 | 5,310 | 0.309309 | 1.19241 | 11.301 |
| R2 | 1 | 60 | 60.002 | 5,225 | 5,225 | 0.308634 | 1.19364 | 11.484 |
| R2 | 2 | 60 | 60.003 | 5,310 | 5,310 | 0.308712 | 1.19702 | 11.300 |

### A validation trace

The selection uses the largest unrounded agreement. The RMSD column is diagnostic. Each row uses the moving average at the indicated update.

| Seed | Elapsed (s) | Update | Agreement | RMSD | Selected |
| --- | --- | --- | --- | --- | --- |
| 0 | 90.010 | 3,498 | 0.4928101 | 4.179242 | Yes |
| 0 | 180.021 | 6,996 | 0.4835258 | 4.300998 | — |
| 0 | 270.031 | 10,559 | 0.4787563 | 4.373783 | — |
| 0 | 360.044 | 14,124 | 0.4780176 | 4.395239 | — |
| 0 | 450.045 | 17,685 | 0.4775566 | 4.414539 | — |
| 0 | 540.050 | 21,270 | 0.4775389 | 4.416199 | — |
| 0 | 600.001 | 23,636 | 0.4770450 | 4.421171 | — |
| 1 | 90.010 | 3,544 | 0.4891047 | 4.215323 | Yes |
| 1 | 180.022 | 7,149 | 0.4871632 | 4.296826 | — |
| 1 | 270.029 | 10,731 | 0.4816864 | 4.374396 | — |
| 1 | 360.040 | 14,321 | 0.4807642 | 4.406304 | — |
| 1 | 450.055 | 17,918 | 0.4810291 | 4.410397 | — |
| 1 | 540.072 | 21,542 | 0.4796618 | 4.425499 | — |
| 1 | 600.001 | 23,962 | 0.4791636 | 4.433116 | — |
| 2 | 90.023 | 3,620 | 0.4885449 | 4.200263 | Yes |
| 2 | 180.024 | 7,227 | 0.4861485 | 4.284677 | — |
| 2 | 270.036 | 10,834 | 0.4832123 | 4.306775 | — |
| 2 | 360.037 | 14,450 | 0.4846977 | 4.330070 | — |
| 2 | 450.049 | 17,993 | 0.4849451 | 4.328655 | — |
| 2 | 540.075 | 21,400 | 0.4845828 | 4.332158 | — |
| 2 | 600.003 | 23,738 | 0.4842706 | 4.339975 | — |

## Development checks before enrollment

The final A pilot `a600_03` selected step 3,207 by agreement. Validation RMSD was 4.172587. Agreement was 0.493144. These scores quantify performance on the development split. They do not predict the test mean.

The grouped comparison uses `chain_sigma800` and `chain_cv05`. Each training complement has a separate fit. The validation fit uses all training records. Each arrow runs from the matched Σ-Net fit to Θ-Net. A gain requires a strict increase for precision and recall or a strict decrease for RMSD and reflections.

| Task | Stratum | Precision | Recall | RMSD (Å) | Reflections | Gains |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | short | 6.67% → 12.92% | 2.48% → 15.35% | 19.248 → 17.929 | 68.25% → 39.68% | 4 / 4 |
| R1 | medium | 2.16% → 1.50% | 1.66% → 1.66% | 20.205 → 19.858 | 50.00% → 28.12% | 2 / 4 |
| R1 | val | 0.10% → 0.93% | 0.29% → 2.64% | 28.304 → 25.721 | 89.29% → 14.29% | 4 / 4 |
| Scratch | short | 0.00% → 4.17% | 0.00% → 3.45% | 19.361 → 17.539 | 100.00% → 50.00% | 4 / 4 |
| Scratch | medium | 1.57% → 1.59% | 1.20% → 1.72% | 20.399 → 20.706 | 30.00% → 43.33% | 2 / 4 |
| Scratch | val | 1.66% → 2.07% | 3.18% → 5.73% | 23.135 → 21.143 | 79.31% → 13.79% | 4 / 4 |

The short cutoff is 85 sites. Only four short training sequences occur in R1-Scratch. The corresponding ratios have large sampling uncertainty. All training examples of a repeated input have one fold assignment. The archived full-data state is a separate reference in the research record.

## Phase 1 numerical certificates

| Backend | Ω | Σ | Θ | Subnormal words | Bit errors | Perturbation cases | Changed bits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro Metal | 85 | 79 | 61 | 16,777,214 | 0 | 15 | 0 |
| MLX CPU | 85 | 79 | 61 | 16,777,214 | 0 | 15 | 0 |
| PyTorch CPU | 85 | 79 | 61 | 16,777,214 | 0 | 15 | 0 |

| Backend | Partition (ms) | Modes (ms) | Raw maximum | Capped maximum | Dense error | Patch maximum (Å) | Disjoint / patch |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M4 Pro Metal | 0.6162 | 0.8612 | 0.5198437 | 0.4842043 | 0.000000035 | 6.4139 | 2 / 4 |
| MLX CPU | 0.6111 | 0.8615 | 0.5198437 | 0.4842043 | 0.000000047 | 6.4139 | 2 / 4 |
| PyTorch CPU | 0.6288 | 0.8460 | 0.5198437 | 0.4842043 | 0.000000047 | 6.4139 | 2 / 4 |

The latency statistic is the largest per-input median over the training and validation sequence registers. The partition timer excludes collection overhead. The mode timer starts with the marginal and transport tables available.

The uncapped four-step counterexample has raw row 6 mass 0.519844. The maximum after double-sided projection is 0.484204. The acceptance check uses the matching capped dense reference. The two integer enclosures and the complete row table are in `results/qualification.json`. The derivation is in [the mathematical specification](MATHEMATICS_THETA.md).

The suite recorded 675 passes. For each state, each of 38 parameter tensors has an independent denominator. The fitted state used 160 updates. A used 40, D used 40, R1 used 40, R2 used 40. 72 pairs give 144 directional comparisons. The maximum errors are 5.86104211e-06 for outputs and 4.70481097e-06 for gradients. 3 evaluations on each path gave 0 byte mismatches.

The two smaller-order groups use separate A validation observations. At order 600, two deterministic graph probes use analytic coordinates. These probes exercise sparse derivatives. They supply no accuracy measurement.

| State | Case | Worst output | Worst gradient |
| --- | --- | --- | --- |
| initial | val64 | 0.0000006864 | 0.0000012111 |
| initial | val128 | 0.0000006963 | 0.0000017554 |
| initial | val256 | 0.0000008665 | 0.0000031312 |
| initial | val600 | 0.0000035065 | 0.0000016427 |
| initial | challenge64 | 0.0000004709 | 0.0000008986 |
| initial | challenge128 | 0.0000004856 | 0.0000005476 |
| initial | challenge256 | 0.0000010454 | 0.0000012583 |
| initial | challenge600 | 0.0000058610 | 0.0000013657 |
| initial | D | 0.0000006166 | 0.0000041423 |
| initial | R1 | 0.0000015399 | 0.0000037388 |
| initial | Scratch | 0.0000021552 | 0.0000003967 |
| initial | R2 | 0.0000009559 | 0.0000009780 |
| fitted | val64 | 0.0000013694 | 0.0000017323 |
| fitted | val128 | 0.0000007955 | 0.0000009643 |
| fitted | val256 | 0.0000013509 | 0.0000027689 |
| fitted | val600 | 0.0000034078 | 0.0000012993 |
| fitted | challenge64 | 0.0000013229 | 0.0000018054 |
| fitted | challenge128 | 0.0000018196 | 0.0000006885 |
| fitted | challenge256 | 0.0000012945 | 0.0000014081 |
| fitted | challenge600 | 0.0000051809 | 0.0000017253 |
| fitted | D | 0.0000009674 | 0.0000028406 |
| fitted | R1 | 0.0000024079 | 0.0000047048 |
| fitted | Scratch | 0.0000044165 | 0.0000004344 |
| fitted | R2 | 0.0000011552 | 0.0000035416 |

## Joint accuracy on A and D

| Method | A seeds | A RMSD | Rank | Agreement | D seeds | D distance | Rank | D squared |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 3 | 4.664601 ± 0.233498 | 6 | 0.43857 ± 0.00202 | 3 | 0.3980561 ± 0.0259517 | 9 | 0.570117 ± 0.037165 |
| Pairmixer | 3 | 4.441626 ± 0.123986 | 4 | 0.44172 ± 0.00443 | 3 | 0.4073435 ± 0.0056150 | 11 | 0.584554 ± 0.006129 |
| EGNN | 3 | 7.512172 ± 1.418795 | 11 | 0.31748 ± 0.05771 | 3 | 0.3920841 ± 0.0054381 | 7 | 0.637407 ± 0.016748 |
| GMT-v1 | 3 | 6.780747 ± 0.748673 | 10 | 0.36733 ± 0.05477 | 1 | 0.4013632 (single) | 10 | 0.670759 (single) |
| BMH-Net | 3 | 6.399805 ± 0.108521 | 9 | 0.37360 ± 0.02402 | 1 | 0.3935320 (single) | 8 | 0.628960 (single) |
| KBC-Net | 3 | 4.509652 ± 0.060022 | 5 | 0.49507 ± 0.00068 | 3 | 0.2402789 ± 0.0003418 | 4 | 0.382409 ± 0.000590 |
| Ω-Net | 3 | 4.419874 ± 0.032205 | 2 | 0.48099 ± 0.00256 | 3 | 0.2554927 ± 0.0007976 | 5 | 0.409012 ± 0.001647 |
| Ω²-Net | 3 | 4.699321 ± 0.022107 | 7 | 0.42753 ± 0.00261 | 3 | 0.3661728 ± 0.0120391 | 6 | 0.581383 ± 0.016779 |
| Ξ-Net | 3 | 4.845202 ± 0.132637 | 8 | 0.42418 ± 0.00529 | 3 | 0.2336532 ± 0.0001019 | 3 | 0.388950 ± 0.000179 |
| Σ-Net | 3 | 4.420723 ± 0.025032 | 3 | 0.48564 ± 0.00412 | 3 | 0.2321118 ± 0.0001917 | 2 | 0.389105 ± 0.000827 |
| Θ-Net | 3 | 4.266102 ± 0.011969 | 1 | 0.48322 ± 0.00281 | 3 | 0.2320219 ± 0.0001752 | 1 | 0.389155 ± 0.000348 |

D uses the rank constraint on squared distances from three-dimensional points. The violation count applies to individual targets before averaging. The floor does not certify the error on unsquared distances.

| Seed | A RMSD | A agreement | D distance | D squared | Target rank | Mean floor | Minimum margin | Violations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 4.2577612 | 0.4864600 | 0.23183943 | 0.3893317 | 12 | 0.1785911 | 0.1807156 | 0 |
| 1 | 4.2607281 | 0.4816911 | 0.23203762 | 0.3887536 | 12 | 0.1785911 | 0.1816238 | 0 |
| 2 | 4.2798160 | 0.4815058 | 0.23218869 | 0.3893794 | 12 | 0.1785911 | 0.1812661 | 0 |

[Accuracy and cost figure](figures/fig1_lineage_pareto_light.pdf)

## Public geometry

The overlap fraction uses nonadjacent pairs below 3 Å on the sequence tasks. R2 uses nonbonded pairs below 1 Å. The reflection fraction counts negative determinants in the unrestricted alignment. Each RMSD column uses proper rotation.

### R1

| Method | RMSD (Å) | Rank | Agreement | Rank | Pair MAE (Å) | Bond MAE (Å) | Overlap | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 17.7949 ± 0.4509 | 5 | 0.2001 ± 0.0062 | 5 | 9.2455 ± 0.2489 | 2.31068 ± 0.04792 | 0.28% | 75.49% |
| Pairmixer | 16.7200 ± 0.5708 | 4 | 0.2048 ± 0.0237 | 4 | 9.1569 ± 0.0935 | 2.35034 ± 0.15114 | 0.41% | 35.29% |
| Ω-Net | 15.6779 ± 0.0244 | 2 | 0.3502 ± 0.0023 | 3 | 7.8651 ± 0.2591 | 1.31532 ± 0.10426 | 0.10% | 51.96% |
| Σ-Net | 15.4395 ± 0.0492 | 1 | 0.4791 ± 0.0012 | 1 | 6.6822 ± 0.0313 | 0.52384 ± 0.02549 | 0.04% | 15.69% |
| Θ-Net | 16.0297 ± 0.5138 | 3 | 0.4608 ± 0.0058 | 2 | 7.0366 ± 0.0841 | 0.47986 ± 0.05239 | 0.06% | 45.10% |

| Θ seed | RMSD | Agreement | Pair MAE | Bond MAE | Overlap | Reflections |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 16.26595 | 0.45816 | 7.06504 | 0.48051 | 0.00045 | 0.50000 |
| 1 | 16.38283 | 0.45681 | 7.10283 | 0.42715 | 0.00094 | 0.52941 |
| 2 | 15.44030 | 0.46750 | 6.94200 | 0.53193 | 0.00036 | 0.32353 |

### R1-Scratch

| Method | RMSD (Å) | Rank | Agreement | Rank | Pair MAE (Å) | Bond MAE (Å) | Overlap | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 22.6067 ± 0.3029 | 5 | 0.1990 ± 0.0046 | 5 | 13.5817 ± 0.0695 | 2.28831 ± 0.06489 | 0.23% | 47.83% |
| Pairmixer | 22.5234 ± 0.0992 | 4 | 0.2059 ± 0.0039 | 4 | 13.4224 ± 0.1316 | 2.20782 ± 0.04955 | 0.22% | 40.58% |
| Ω-Net | 21.2870 ± 0.1531 | 2 | 0.2846 ± 0.0085 | 3 | 12.7400 ± 0.4108 | 1.93371 ± 0.05718 | 0.30% | 44.93% |
| Σ-Net | 21.4469 ± 0.0265 | 3 | 0.3966 ± 0.0003 | 2 | 10.3496 ± 0.0589 | 0.53421 ± 0.00775 | 0.05% | 73.91% |
| Θ-Net | 19.9682 ± 0.0566 | 1 | 0.4039 ± 0.0025 | 1 | 10.4564 ± 0.0318 | 0.52189 ± 0.02258 | 0.04% | 26.09% |

| Θ seed | RMSD | Agreement | Pair MAE | Bond MAE | Overlap | Reflections |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 20.02141 | 0.40101 | 10.43334 | 0.53201 | 0.00048 | 0.34783 |
| 1 | 19.97438 | 0.40553 | 10.44311 | 0.53765 | 0.00049 | 0.17391 |
| 2 | 19.90875 | 0.40513 | 10.49268 | 0.49602 | 0.00034 | 0.26087 |

### R2

| Method | RMSD (Å) | Rank | Agreement | Rank | Pair MAE (Å) | Bond MAE (Å) | Overlap | Reflections |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 1.1840 ± 0.0040 | 5 | 0.9160 ± 0.0010 | 5 | 0.3796 ± 0.0023 | 0.27846 ± 0.00278 | 3.92% | 52.27% |
| Pairmixer | 1.1831 ± 0.0299 | 3 | 0.9170 ± 0.0023 | 4 | 0.3766 ± 0.0071 | 0.27641 ± 0.00409 | 3.88% | 51.73% |
| Ω-Net | 1.1833 ± 0.0092 | 4 | 0.9217 ± 0.0012 | 3 | 0.3712 ± 0.0017 | 0.15445 ± 0.00548 | 0.01% | 33.73% |
| Σ-Net | 1.1783 ± 0.0042 | 1 | 0.9290 ± 3.195e-05 | 1 | 0.3057 ± 0.0007 | 0.01460 ± 0.00042 | 0.01% | 30.67% |
| Θ-Net | 1.1793 ± 0.0049 | 2 | 0.9289 ± 0.0001 | 2 | 0.3058 ± 0.0007 | 0.01462 ± 0.00053 | 0.01% | 30.80% |

| Θ seed | RMSD | Agreement | Pair MAE | Bond MAE | Overlap | Reflections |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1.18383 | 0.92880 | 0.30648 | 0.01521 | 0.00006 | 0.31400 |
| 1 | 1.17406 | 0.92901 | 0.30507 | 0.01419 | 0.00006 | 0.30400 |
| 2 | 1.18006 | 0.92890 | 0.30586 | 0.01445 | 0.00006 | 0.30600 |

[Public geometry figure](figures/fig3_public_geometry_light.pdf)

## Contact audit

Use the strict distance cutoff of 8.0 Å and contour separation of at least 12. The entry calculation retains all realizations. The digest calculation counts each observable sequence once per seed and takes the union of its true pairs. Each uniform control samples without replacement at the observed call count for that input. The last stage includes all contacts in the final coordinates. Some arise outside the recruited support. The number of imposed edges before relaxation is a separate diagnostic.

The paired cluster bootstrap uses 5,000 resamples and seed 2026. Each interval contains the central 95% of finite resamples. Parentheses give the usable count. One draw includes all coordinate realizations and seeds for each sampled digest. Tail probabilities use the exact finite-population law per seed. Repeated seeds do not increase the number of distinct inputs.

### R1 on 9 distinct inputs

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense · entry | 919 | 156 | 0 | 919 | 2.3398 | 0.00% | 0.00% | 0.000000 | 0.004353 |
| Dense · digest | 191 | 42 | 0 | 191 | 0.4971 | 0.00% | 0.00% | 0.000000 | 0.004267 |
| Pairmixer · entry | 1,050 | 156 | 0 | 1,050 | 2.9337 | 0.00% | 0.00% | 0.000000 | 0.004865 |
| Pairmixer · digest | 285 | 42 | 0 | 285 | 0.7050 | 0.00% | 0.00% | 0.000000 | 0.004312 |
| Ω-Net · entry | 2,127 | 156 | 2 | 2,125 | 4.1693 | 0.09% | 1.28% | 0.001752 | 0.003652 |
| Ω-Net · digest | 570 | 42 | 1 | 569 | 1.2220 | 0.18% | 2.38% | 0.003268 | 0.003994 |
| Σ-Net · entry | 314 | 156 | 0 | 314 | 1.0898 | 0.00% | 0.00% | 0.000000 | 0.004638 |
| Σ-Net · digest | 106 | 42 | 0 | 106 | 0.3044 | 0.00% | 0.00% | 0.000000 | 0.004114 |
| Θ-Net · entry | 205 | 156 | 0 | 205 | 0.7419 | 0.00% | 0.00% | 0.000000 | 0.004110 |
| Θ-Net · digest | 69 | 42 | 0 | 69 | 0.2050 | 0.00% | 0.00% | 0.000000 | 0.003693 |

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seed 0 · entry | 72 | 52 | 0 | 72 | 0.3159 | 0.00% | 0.00% | 0.000000 | 0.005094 |
| Seed 0 · digest | 20 | 14 | 0 | 20 | 0.0768 | 0.00% | 0.00% | 0.000000 | 0.004519 |
| Seed 1 · entry | 26 | 52 | 0 | 26 | 0.0377 | 0.00% | 0.00% | 0.000000 | 0.000966 |
| Seed 1 · digest | 10 | 14 | 0 | 10 | 0.0237 | 0.00% | 0.00% | 0.000000 | 0.001979 |
| Seed 2 · entry | 107 | 52 | 0 | 107 | 0.3884 | 0.00% | 0.00% | 0.000000 | 0.004885 |
| Seed 2 · digest | 39 | 14 | 0 | 39 | 0.1044 | 0.00% | 0.00% | 0.000000 | 0.003940 |

#### Five stages

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Entry · 1 Proposals | 69,057 | 156 | 156 | 68,901 | 145.8286 | 0.23% | 100.00% | 0.004508 | 0.004214 |
| Entry · 2 Live slots | 68,940 | 156 | 156 | 68,784 | 145.7679 | 0.23% | 100.00% | 0.004515 | 0.004219 |
| Entry · 3 Recruited | 996 | 156 | 20 | 976 | 2.5711 | 2.01% | 12.82% | 0.034722 | 0.004464 |
| Entry · Imposed | 236 | 156 | 0 | 236 | 0.9468 | 0.00% | 0.00% | 0.000000 | 0.004830 |
| Entry · 4 Imposed and reached | 152 | 156 | 0 | 152 | 0.5719 | 0.00% | 0.00% | 0.000000 | 0.003714 |
| Entry · 5 Final | 205 | 156 | 0 | 205 | 0.7419 | 0.00% | 0.00% | 0.000000 | 0.004110 |
| Entry · Final calls within recruited patches | 152 | 156 | 0 | 152 | 0.5719 | 0.00% | 0.00% | 0.000000 | 0.003714 |
| Entry · Weld proposals | 0 | 156 | 0 | 0 | 0.0000 | — | 0.00% | 0.000000 | 0.000000 |
| Digest · 1 Proposals | 17,556 | 42 | 42 | 17,514 | 38.6500 | 0.24% | 100.00% | 0.004773 | 0.004393 |
| Digest · 2 Live slots | 17,520 | 42 | 42 | 17,478 | 38.6135 | 0.24% | 100.00% | 0.004783 | 0.004397 |
| Digest · 3 Recruited | 287 | 42 | 4 | 283 | 0.6527 | 1.39% | 9.52% | 0.024316 | 0.003968 |
| Digest · Imposed | 84 | 42 | 0 | 84 | 0.2448 | 0.00% | 0.00% | 0.000000 | 0.003886 |
| Digest · 4 Imposed and reached | 50 | 42 | 0 | 50 | 0.1485 | 0.00% | 0.00% | 0.000000 | 0.003228 |
| Digest · 5 Final | 69 | 42 | 0 | 69 | 0.2050 | 0.00% | 0.00% | 0.000000 | 0.003693 |
| Digest · Final calls within recruited patches | 50 | 42 | 0 | 50 | 0.1485 | 0.00% | 0.00% | 0.000000 | 0.003228 |
| Digest · Weld proposals | 0 | 42 | 0 | 0 | 0.0000 | — | 0.00% | 0.000000 | 0.000000 |

Of 0 grouped hits, 0 were on imposed edges. The remaining 0 hits were outside that set. Of 84 imposed edges, 50 reached the distance threshold. These intersections describe the final coordinates. They cannot establish a causal effect of a patch.

#### Input uncertainty

The interval for excess hits lies below zero. The point comparison and the uncertainty calculation answer separate questions. The uniform control fixes each call count. It does not preserve geometric dependencies.

| Method | Proper RMSD | Reflections | Grouped hits | Hits less uniform | Grouped F1 |
| --- | --- | --- | --- | --- | --- |
| Dense | [16.49365, 19.64810] (5,000) | [0.54441, 0.89310] (5,000) | [0.00000, 0.00000] (5,000) | [-1.33566, -0.03983] (5,000) | [0.00000, 0.00000] (5,000) |
| Pairmixer | [14.46191, 19.16410] (5,000) | [0.13094, 0.54548] (5,000) | [0.00000, 0.00000] (5,000) | [-1.60987, -0.13055] (5,000) | [0.00000, 0.00000] (5,000) |
| Ω-Net | [14.29839, 17.80442] (5,000) | [0.35134, 0.73078] (5,000) | [0.00000, 3.00000] (5,000) | [-1.76263, 1.68118] (5,000) | [0.00000, 0.00968] (5,000) |
| Σ-Net | [14.46363, 17.63812] (5,000) | [0.00000, 0.47626] (5,000) | [0.00000, 0.00000] (5,000) | [-0.71701, 0.00000] (5,000) | [0.00000, 0.00000] (5,000) |
| Θ-Net | [14.82609, 18.22908] (5,000) | [0.11999, 0.83784] (5,000) | [0.00000, 0.00000] (5,000) | [-0.48087, -0.00853] (5,000) | [0.00000, 0.00000] (5,000) |

| Method | Precision | Recall | Right tail by seed |
| --- | --- | --- | --- |
| Dense | [0.00000, 0.00000] (5,000) | [0.00000, 0.00000] (4,997) | 1.000000 / 1.000000 / 1.000000 |
| Pairmixer | [0.00000, 0.00000] (5,000) | [0.00000, 0.00000] (4,997) | 1.000000 / 1.000000 / 1.000000 |
| Ω-Net | [0.00000, 0.00524] (5,000) | [0.00000, 0.08333] (4,997) | 1.000000 / 1.000000 / 0.310629 |
| Σ-Net | [0.00000, 0.00000] (4,997) | [0.00000, 0.00000] (4,997) | 1.000000 / 1.000000 / 1.000000 |
| Θ-Net | [0.00000, 0.00000] (5,000) | [0.00000, 0.00000] (4,997) | 1.000000 / 1.000000 / 1.000000 |

The following paired differences subtract Σ-Net from Θ-Net.

| Quantity | Interval |
| --- | --- |
| rmsd | [-0.55327, 2.11542] (5,000) |
| agreement | [-0.02518, -0.01177] (5,000) |
| mae | [0.12442, 0.57942] (5,000) |
| bond | [-0.08052, 0.01382] (5,000) |
| reflected | [-0.05266, 0.73958] (5,000) |
| overlap | [-0.00074, 0.00093] (5,000) |
| hits | [0.00000, 0.00000] (5,000) |
| excess | [-0.05285, 0.28726] (5,000) |
| precision | [0.00000, 0.00000] (4,997) |
| recall | [0.00000, 0.00000] (4,997) |
| f1 | [0.00000, 0.00000] (5,000) |

#### Fixed-state validation controls

Every variant uses the same selected weights within a seed. These are validation comparisons. The table pools grouped counts across seeds. The figure gives the mean of defined seed rates. The two estimators can differ.

| Variant | Hits | Calls | Uniform hits | Precision | Recall | F1 | Proper RMSD | Sheets 0 / 1 / 2 / 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full | 48 | 5,703 | 13.5874 | 0.84% | 2.34% | 0.012384 | 25.7559 | 63 / 14 / 5 / 2 |
| No coaxial holonomy | 30 | 4,170 | 9.9629 | 0.72% | 1.46% | 0.009648 | 25.6639 | 48 / 11 / 4 / 21 |
| No chiral screw shift | 51 | 5,679 | 13.5457 | 0.90% | 2.49% | 0.013199 | 25.8164 | 59 / 9 / 4 / 12 |
| No thermodynamic ensemble | 49 | 5,899 | 14.0432 | 0.83% | 2.39% | 0.012330 | 25.8524 | 34 / 25 / 20 / 5 |
| Disjoint selection | 50 | 5,706 | 13.5965 | 0.88% | 2.44% | 0.012895 | 25.7607 | 40 / 32 / 5 / 7 |
| Sheet zero | 48 | 5,596 | 13.3354 | 0.86% | 2.34% | 0.012557 | 25.7480 | 84 / 0 / 0 / 0 |

### R1-Scratch on 21 distinct inputs

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense · entry | 19,968 | 1,359 | 33 | 19,935 | 46.3742 | 0.17% | 2.43% | 0.003095 | 0.004349 |
| Dense · digest | 19,813 | 1,347 | 33 | 19,780 | 46.0988 | 0.17% | 2.45% | 0.003119 | 0.004357 |
| Pairmixer · entry | 17,620 | 1,359 | 37 | 17,583 | 41.5548 | 0.21% | 2.72% | 0.003899 | 0.004379 |
| Pairmixer · digest | 17,487 | 1,347 | 37 | 17,450 | 41.3060 | 0.21% | 2.75% | 0.003929 | 0.004386 |
| Ω-Net · entry | 24,181 | 1,359 | 65 | 24,116 | 57.6658 | 0.27% | 4.78% | 0.005090 | 0.004516 |
| Ω-Net · digest | 23,976 | 1,347 | 65 | 23,911 | 57.3076 | 0.27% | 4.83% | 0.005134 | 0.004526 |
| Σ-Net · entry | 3,961 | 1,359 | 5 | 3,956 | 9.3264 | 0.13% | 0.37% | 0.001880 | 0.003506 |
| Σ-Net · digest | 3,949 | 1,347 | 5 | 3,944 | 9.3119 | 0.13% | 0.37% | 0.001888 | 0.003517 |
| Θ-Net · entry | 3,638 | 1,359 | 30 | 3,608 | 8.4106 | 0.82% | 2.21% | 0.012007 | 0.003366 |
| Θ-Net · digest | 3,628 | 1,347 | 30 | 3,598 | 8.3955 | 0.83% | 2.23% | 0.012060 | 0.003375 |

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seed 0 · entry | 1,161 | 453 | 9 | 1,152 | 2.6733 | 0.78% | 1.99% | 0.011152 | 0.003313 |
| Seed 0 · digest | 1,157 | 449 | 9 | 1,148 | 2.6685 | 0.78% | 2.00% | 0.011208 | 0.003323 |
| Seed 1 · entry | 1,278 | 453 | 8 | 1,270 | 3.0162 | 0.63% | 1.77% | 0.009243 | 0.003485 |
| Seed 1 · digest | 1,276 | 449 | 8 | 1,268 | 3.0138 | 0.63% | 1.78% | 0.009275 | 0.003494 |
| Seed 2 · entry | 1,199 | 453 | 13 | 1,186 | 2.7211 | 1.08% | 2.87% | 0.015738 | 0.003294 |
| Seed 2 · digest | 1,195 | 449 | 13 | 1,182 | 2.7132 | 1.09% | 2.90% | 0.015815 | 0.003301 |

#### Five stages

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Entry · 1 Proposals | 555,126 | 1,359 | 1,341 | 553,785 | 1,331.5598 | 0.24% | 98.68% | 0.004820 | 0.004786 |
| Entry · 2 Live slots | 101,529 | 1,359 | 315 | 101,214 | 292.4136 | 0.31% | 23.18% | 0.006123 | 0.005684 |
| Entry · 3 Recruited | 241 | 1,359 | 0 | 241 | 0.7936 | 0.00% | 0.00% | 0.000000 | 0.000992 |
| Entry · Imposed | 56 | 1,359 | 0 | 56 | 0.1466 | 0.00% | 0.00% | 0.000000 | 0.000207 |
| Entry · 4 Imposed and reached | 32 | 1,359 | 0 | 32 | 0.0960 | 0.00% | 0.00% | 0.000000 | 0.000138 |
| Entry · 5 Final | 3,638 | 1,359 | 30 | 3,608 | 8.4106 | 0.82% | 2.21% | 0.012007 | 0.003366 |
| Entry · Final calls within recruited patches | 33 | 1,359 | 0 | 33 | 0.0974 | 0.00% | 0.00% | 0.000000 | 0.000140 |
| Entry · Weld proposals | 105 | 1,359 | 15 | 90 | 0.2854 | 14.29% | 1.10% | 0.020492 | 0.000390 |
| Digest · 1 Proposals | 548,682 | 1,347 | 1,329 | 547,353 | 1,320.8905 | 0.24% | 98.66% | 0.004832 | 0.004803 |
| Digest · 2 Live slots | 95,097 | 1,347 | 303 | 94,794 | 281.7722 | 0.32% | 22.49% | 0.006283 | 0.005843 |
| Digest · 3 Recruited | 215 | 1,347 | 0 | 215 | 0.7413 | 0.00% | 0.00% | 0.000000 | 0.000949 |
| Digest · Imposed | 53 | 1,347 | 0 | 53 | 0.1430 | 0.00% | 0.00% | 0.000000 | 0.000204 |
| Digest · 4 Imposed and reached | 30 | 1,347 | 0 | 30 | 0.0935 | 0.00% | 0.00% | 0.000000 | 0.000136 |
| Digest · 5 Final | 3,628 | 1,347 | 30 | 3,598 | 8.3955 | 0.83% | 2.23% | 0.012060 | 0.003375 |
| Digest · Final calls within recruited patches | 31 | 1,347 | 0 | 31 | 0.0950 | 0.00% | 0.00% | 0.000000 | 0.000138 |
| Digest · Weld proposals | 102 | 1,347 | 15 | 87 | 0.2818 | 14.71% | 1.11% | 0.020704 | 0.000389 |

Of 30 grouped hits, 0 were on imposed edges. The remaining 30 hits were outside that set. Of 53 imposed edges, 30 reached the distance threshold. These intersections describe the final coordinates. They cannot establish a causal effect of a patch.

#### Input uncertainty

The interval for excess hits lies above zero. The point comparison and the uncertainty calculation answer separate questions. The uniform control fixes each call count. It does not preserve geometric dependencies.

| Method | Proper RMSD | Reflections | Grouped hits | Hits less uniform | Grouped F1 |
| --- | --- | --- | --- | --- | --- |
| Dense | [19.57140, 26.10808] (5,000) | [0.37681, 0.59091] (5,000) | [6.00000, 68.00000] (5,000) | [-34.46389, 8.14956] (5,000) | [0.00105, 0.00527] (5,000) |
| Pairmixer | [19.31506, 26.23221] (5,000) | [0.27155, 0.54545] (5,000) | [15.00000, 63.00000] (5,000) | [-24.74008, 16.44706] (5,000) | [0.00211, 0.00740] (5,000) |
| Ω-Net | [18.57571, 24.43022] (5,000) | [0.30303, 0.60876] (5,000) | [19.00000, 126.00000] (5,000) | [-11.56793, 30.20997] (5,000) | [0.00313, 0.00652] (5,000) |
| Σ-Net | [18.35756, 25.00796] (5,000) | [0.53839, 0.92000] (5,000) | [0.00000, 12.00000] (5,000) | [-11.34885, 2.89113] (5,000) | [0.00000, 0.00513] (5,000) |
| Θ-Net | [17.22937, 23.05394] (5,000) | [0.13889, 0.39683] (5,000) | [6.00000, 60.00000] (5,000) | [0.17681, 48.95115] (5,000) | [0.00346, 0.02334] (5,000) |

| Method | Precision | Recall | Right tail by seed |
| --- | --- | --- | --- |
| Dense | [0.00057, 0.00283] (5,000) | [0.00732, 0.04040] (5,000) | 0.981671 / 0.573684 / 0.956435 |
| Pairmixer | [0.00114, 0.00403] (5,000) | [0.01494, 0.04529] (5,000) | 0.348370 / 0.901886 / 0.740955 |
| Ω-Net | [0.00168, 0.00342] (5,000) | [0.02078, 0.07816] (5,000) | 0.124427 / 0.169229 / 0.821256 |
| Σ-Net | [0.00000, 0.00352] (5,000) | [0.00000, 0.00984] (5,000) | 0.953310 / 0.953552 / 0.623454 |
| Θ-Net | [0.00244, 0.01639] (5,000) | [0.00599, 0.04234] (5,000) | 0.001666 / 0.011764 / 0.000005 |

The following paired differences subtract Σ-Net from Θ-Net.

| Quantity | Interval |
| --- | --- |
| rmsd | [-2.40950, -0.67748] (5,000) |
| agreement | [-0.00089, 0.01534] (5,000) |
| mae | [-0.13659, 0.32326] (5,000) |
| bond | [-0.04503, 0.02192] (5,000) |
| reflected | [-0.74242, -0.20833] (5,000) |
| overlap | [-0.00020, 0.00006] (5,000) |
| hits | [5.00000, 51.00000] (5,000) |
| excess | [5.08071, 53.03436] (5,000) |
| precision | [0.00193, 0.01391] (5,000) |
| recall | [0.00454, 0.03581] (5,000) |
| f1 | [0.00276, 0.01976] (5,000) |

#### Fixed-state validation controls

Every variant uses the same selected weights within a seed. These are validation comparisons. The table pools grouped counts across seeds. The figure gives the mean of defined seed rates. The two estimators can differ.

| Variant | Hits | Calls | Uniform hits | Precision | Recall | F1 | Proper RMSD | Sheets 0 / 1 / 2 / 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full | 19 | 1,212 | 2.5043 | 1.57% | 4.03% | 0.022579 | 21.1620 | 82 / 4 / 1 / 0 |
| No coaxial holonomy | 17 | 786 | 1.3846 | 2.16% | 3.61% | 0.027049 | 20.5138 | 83 / 3 / 0 / 1 |
| No chiral screw shift | 21 | 1,243 | 2.5741 | 1.69% | 4.46% | 0.024504 | 21.1912 | 72 / 13 / 2 / 0 |
| No thermodynamic ensemble | 28 | 1,233 | 2.4515 | 2.27% | 5.94% | 0.032864 | 21.3585 | 71 / 15 / 1 / 0 |
| Disjoint selection | 19 | 1,193 | 2.4948 | 1.59% | 4.03% | 0.022837 | 21.1662 | 82 / 2 / 2 / 1 |
| Sheet zero | 19 | 1,186 | 2.4992 | 1.60% | 4.03% | 0.022933 | 21.1730 | 87 / 0 / 0 / 0 |

[Contact figure](figures/fig2_teichmuller_contacts_light.pdf)

## Scaling and resource use

The eager FP32 sweep uses 1 warmup and 3 timed samples at each order. Each phase synchronizes before and after the operation. Forward time excludes preparation. The full update includes a supervised analytic-helix loss, derivatives, clipping, both Adam moments and the moving average. The earlier Σ-Net scaling step used a coordinate-energy objective. This difference limits optimizer comparisons. Device peaks use decimal GB. The watchdog sums resident memory, active allocation and cached allocation.

| Order | Preparation (ms) | Forward (ms) | Peak (GB) | Step (ms) | Step peak (GB) |
| --- | --- | --- | --- | --- | --- |
| 256 | 8.677 | 10.331 | 0.119 | 30.009 | 0.199 |
| 512 | 24.545 | 17.082 | 0.229 | 53.861 | 0.527 |
| 1,024 | 14.257 | 23.463 | 0.419 | 90.508 | 0.555 |
| 2,048 | 27.353 | 38.947 | 0.710 | 159.557 | 1.103 |
| 4,096 | 56.103 | 74.232 | 1.366 | 295.345 | 1.694 |
| 8,192 | 112.496 | 139.265 | 1.933 | 566.622 | 2.602 |
| 16,384 | 232.095 | 295.981 | 2.319 | 1,182.957 | 4.278 |
| 32,768 | 485.637 | 641.896 | 3.551 | 2,404.331 | 8.231 |

Fit slopes on the log scale from N = 2,048 through 32,768. Parentheses give the number of measured points. A fit requires at least three observations. Missing series receive no extrapolation.

| Method | Preparation | Forward | Forward peak | Step | Step peak |
| --- | --- | --- | --- | --- | --- |
| Dense | — | — | — | — | — |
| Pairmixer | — | — | — | — | — |
| EGNN | 1.9058 (5) | 0.9741 (5) | 0.5479 (5) | 1.0380 (3) | 0.7236 (3) |
| GMT-v1 | — | 1.2498 (5) | 0.4058 (5) | — | — |
| BMH-Net | — | 0.9269 (5) | 0.9318 (5) | — | — |
| KBC-Net | 0.9924 (5) | 1.0109 (5) | 0.6846 (5) | — | — |
| Ω-Net | 1.0639 (5) | 1.0098 (5) | 0.9727 (5) | — | — |
| Ω²-Net | 0.8112 (5) | 0.9922 (5) | 0.6517 (5) | — | — |
| Ξ-Net | 1.0481 (5) | 0.9890 (5) | 0.6474 (5) | 1.0896 (5) | 0.7904 (5) |
| Σ-Net | 1.0203 (5) | 1.0565 (5) | 0.5167 (5) | 1.0001 (5) | 0.6770 (5) |
| Θ-Net | 1.0349 (5) | 1.0081 (5) | 0.5408 (5) | 0.9829 (5) | 0.7135 (5) |

### Median forward time in milliseconds

| Method | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 236.181 | 1,272.534 | 8,400.578 | 97,587.308 | — | — | — | — |
| Pairmixer | 143.985 | 568.510 | 2,384.766 | 11,953.680 | — | — | — | — |
| EGNN | 7.269 | 11.006 | 16.101 | 30.023 | 61.171 | 114.167 | 230.720 | 452.256 |
| GMT-v1 | 64.528 | 117.918 | 252.387 | 597.098 | 1,495.771 | 3,540.944 | 8,480.495 | 19,072.829 |
| BMH-Net | 125.016 | 142.491 | 182.639 | 282.777 | 491.465 | 933.560 | 1,807.192 | 3,663.107 |
| KBC-Net | 236.686 | 314.507 | 479.566 | 777.460 | 1,467.116 | 2,956.421 | 6,041.175 | 12,732.534 |
| Ω-Net | 53.864 | 99.072 | 194.112 | 367.602 | 710.789 | 1,428.982 | 2,955.402 | 5,968.135 |
| Ω²-Net | 33.573 | 41.805 | 61.541 | 104.843 | 197.277 | 375.931 | 756.059 | 1,668.320 |
| Ξ-Net | 13.547 | 16.996 | 32.801 | 64.686 | 115.438 | 248.953 | 492.525 | 964.671 |
| Σ-Net | 8.508 | 14.856 | 20.884 | 37.409 | 72.318 | 145.992 | 301.410 | 713.274 |
| Θ-Net | 10.331 | 17.082 | 23.463 | 38.947 | 74.232 | 139.265 | 295.981 | 641.896 |

### Peak forward allocation in GB

| Method | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 0.164 | 0.529 | 2.005 | 7.807 | — | — | — | — |
| Pairmixer | 0.117 | 0.435 | 1.476 | 5.809 | — | — | — | — |
| EGNN | 0.090 | 0.174 | 0.343 | 0.680 | 1.084 | 1.480 | 2.205 | 3.186 |
| GMT-v1 | 0.102 | 0.246 | 0.598 | 1.382 | 2.299 | 2.799 | 3.680 | 4.460 |
| BMH-Net | 0.028 | 0.053 | 0.107 | 0.210 | 0.419 | 0.833 | 1.661 | 2.666 |
| KBC-Net | 0.131 | 0.260 | 0.515 | 1.027 | 1.271 | 1.761 | 3.517 | 6.626 |
| Ω-Net | 0.424 | 0.843 | 0.295 | 0.419 | 0.826 | 1.690 | 3.132 | 6.262 |
| Ω²-Net | 0.174 | 0.374 | 0.858 | 1.561 | 2.016 | 2.734 | 4.830 | 9.656 |
| Ξ-Net | 0.074 | 0.152 | 0.289 | 0.493 | 0.787 | 1.319 | 2.099 | 2.846 |
| Σ-Net | 0.123 | 0.231 | 0.423 | 0.755 | 1.366 | 1.921 | 2.243 | 3.532 |
| Θ-Net | 0.119 | 0.229 | 0.419 | 0.710 | 1.366 | 1.933 | 2.319 | 3.551 |

[Scaling and parity figure](figures/fig4_scaling_parity_light.pdf)

### Update time (ms)

| Method | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 804.220 | — | — | — | — | — | — | — |
| Pairmixer | 390.728 | 1,729.823 | — | — | — | — | — | — |
| EGNN | 18.907 | 27.745 | 54.481 | 108.962 | 223.976 | 459.418 | — | — |
| GMT-v1 | — | — | — | — | — | — | — | — |
| BMH-Net | — | — | — | — | — | — | — | — |
| KBC-Net | 262.043 | 503.167 | 1,003.349 | — | — | — | — | — |
| Ω-Net | 144.598 | 242.092 | — | — | — | — | — | — |
| Ω²-Net | 175.649 | 247.457 | 443.176 | 714.867 | 1,309.254 | — | — | — |
| Ξ-Net | 32.389 | 48.916 | 110.284 | 197.532 | 401.022 | 836.254 | 1,906.503 | 3,954.304 |
| Σ-Net | 20.438 | 40.844 | 75.988 | 153.343 | 296.038 | 563.785 | 1,161.999 | 2,477.766 |
| Θ-Net | 30.009 | 53.861 | 90.508 | 159.557 | 295.345 | 566.622 | 1,182.957 | 2,404.331 |

### Peak update allocation (GB)

| Method | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 | 32,768 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Dense | 2.903 | — | — | — | — | — | — | — |
| Pairmixer | 1.900 | 5.104 | — | — | — | — | — | — |
| EGNN | 0.504 | 0.998 | 1.912 | 2.954 | 4.368 | 8.055 | — | — |
| GMT-v1 | — | — | — | — | — | — | — | — |
| BMH-Net | — | — | — | — | — | — | — | — |
| KBC-Net | 2.438 | 4.383 | 7.279 | — | — | — | — | — |
| Ω-Net | 0.978 | 1.722 | — | — | — | — | — | — |
| Ω²-Net | 0.510 | 1.014 | 1.903 | 3.228 | 5.778 | — | — | — |
| Ξ-Net | 0.163 | 0.394 | 0.507 | 0.966 | 1.587 | 2.814 | 4.919 | 8.491 |
| Σ-Net | 0.227 | 0.672 | 0.587 | 1.097 | 1.756 | 2.519 | 4.214 | 7.395 |
| Θ-Net | 0.199 | 0.527 | 0.555 | 1.103 | 1.694 | 2.602 | 4.278 | 8.231 |

## Verification and limits

All 2,665 historical inventory entries matched. The count includes overlaps between tables. The six counts are 663, 487, 158, 809, 190, 358. The check also covers the source pins and separate Scratch archive. The Θ-Net enrollment contains 316 files.

Byte replay covered 15 saved states and 3,009 predictions, including the validation controls. The changed prediction count was 0. The verifier rejected 105 in-memory corruptions. All five byte-preserved input manifests belong to each complete release scan.

The device process count was limited to 1. The training cache cap was 2 GB. The scaling cache cap was 250 MB. The largest combined reading was 9.35239 GB. The combined limit was 10.5 GB. The number of blocked network attempts was 0. Training consumed 3240.18 measured seconds. The sum of worker intervals was 3390.28 s.

R1-Scratch reuses a stratified registered pool. It is an independent fit within its own partition. It does not establish transfer to a new source population. Small numbers of distinct observations and repeated inputs limit inference. The selection rule uses validation agreement on both sequence tasks. The validation controls describe one selected state per seed. They do not estimate the effect of retraining a reduced model.

The machine-readable release is [the aggregate](results/theta_measurements.json). The enrolled inputs are in [the source table](results/theta_code_lock/sha256_before_runs.txt). The [research record](research.md) includes unsuccessful numerical trials. Run the following command at the workspace root.

```sh
.cache/env/bin/python -B verify_release.py --replay
```
