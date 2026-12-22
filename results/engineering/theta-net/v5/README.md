(c) 2026 Vlad-Andrei Pomirleanu

# SchurOp v3

SchurOp v3 estimates a screened scalar potential and a three-component force at each input site. This release compares six new variants with 13 families from two earlier studies on the same N2 inputs. The largest input has 1,048,576 sites.

## Main findings

All five energy variants gave lower potential and force errors than the best eligible earlier family on each of the 16 test cases. The full 32-slot model had the lowest mean energy–force residual. The two-level control had the lowest mean potential error and was the fastest of the five energy variants on the scan.

The first three numerical columns give relative errors and the dimensionless energy residual averaged over the 16 tests. The last three refer to the 1,048,576-site scan. Times are medians after preparation.

| Family | Test potential | Test force | Residual | Scan force | Forward s | Step s |
|---|---:|---:|---:|---:|---:|---:|
| SchurOp-v2-32 | 0.445520 | 0.337373 | 0.866101 | 2.238484 | 3.107 | 16.510 |
| SchurOp-v3-16 | 0.052562 | 0.025935 | 0.076056 | 0.123433 | 25.346 | 46.342 |
| SchurOp-v3-32 | 0.052494 | 0.025999 | 0.044529 | 0.053513 | 27.198 | 49.795 |
| SchurOp-v3-BF16 | 0.052563 | 0.025935 | 0.076780 | 0.123435 | 25.181 | 46.468 |
| SchurOp-v3-Det16 | 0.052562 | 0.025935 | 0.076058 | 0.123433 | 26.910 | 49.592 |
| DirectForce-v3-16 | 0.057603 | 0.476259 | 0.328570 | 0.772886 | 16.667 | 32.367 |
| TwoLevelNoMeso-v3-16 | 0.052393 | 0.025942 | 0.047419 | 0.053274 | 18.672 | 39.608 |

Each new family has 750,657 trainable scalars. Each fit used 4,000 matched updates. The 18 scan trials each completed a supervised update. The largest observed active allocation was 0.70231 GB and the largest combined observation was 3.34471 GB. The new methods cost more time than v2-32. No method kept every test residual below 0.05.

The two-level control gives no evidence that the extra intermediate partition is essential on these inputs. It also changes the global capacity, so the two effects cannot be separated here. One host restart interrupted an incomplete fit. The frozen runner checked the ten completed fits and restarted the incomplete one from its initial state.

## Verification record

The frozen replay reproduced all 414 new output digests, including 69 for Det16. The largest relative score difference was zero. All 13 protected directory inventories matched. See the [reproduction record](results/reproduction.json). The original measurements include 813 earlier predictions. No earlier family was retrained.

## Start here

- Read [Results](RESULTS.md) for the numerical findings, comparison limits and resource peaks.
- Use [Comparisons](COMPARISONS.md) to compare models on the same structure and size.
- Read [Mathematics](MATHEMATICS.md) for the operator and its derivatives.
- Read [Research notes](research.md) for the development failures and the contribution of the different energy terms.
- Use the [Handoff](handoff.md) for system requirements, source locations, enrollment and replay details.

## Verify the files

Use the original directory layout on the recorded Apple M4 Pro system. Keep the 13 protected directories in place. The programs read the existing local interpreter, libraries, reference data and old results. The release contains no duplicates of those archives. It cannot run by itself on an empty system.

Open a terminal in the release root. Run the following command first.

```sh
./verify_published.py
```

Check for an exit status of zero. This command checks the [manifest](RELEASE.sha256), source enrollment, stored results, tables, figure files and all protected directory inventories. It reads the protected files in full. It does not train a model.

To recompute the new predictions from the selected states, use the following command. Allow time for the large structures and displaced geometries.

```sh
./verify_release.py --replay
```

Replay compares the new scores with their original values. It also checks every Det16 output digest. It does not replace the stored timings or train the earlier models. After enrollment, `./verify_release.py --precheck` checks the frozen qualification files. It does not repeat the development fits. Keep the [source inventory](results/code_lock/sha256_before_runs.txt) and the [protocol](protocol/criteria.json) unchanged.

## Read the data

Use [metrics.csv](results/metrics.csv) for the three seeds. Select rows by model, system, site count and seed. The test and scaling flags can both be true. Count each input once when you combine sets. A blank cell indicates an unavailable measurement. The status column identifies earlier memory exclusions.

Use [regions.csv](results/regions.csv) for the two spatial comparisons. For the scan, the split uses distance to the nearest other site. For 7K00, it uses distance to the centroid. Only seed 13 has matched stored fields across the earlier and current models. The two sets of regions have different physical meanings.

[Fit files](results/fits/N2) give the validation trace and selected checkpoint. [Measurements](results/evaluation) give preparation time, forward time, update time and memory use. The timed update uses a separate optimizer and preserves the selected weights. [Replay records](results/replay) hold the checks against the first measurements. All elapsed times are observations on this host.

## Interpret the model

The 16-slot model uses six global pivots, two groups of three intermediate pivots and four leaf pivots. The 32-slot model doubles these capacities. A bounded neighbor basis and a symmetric charge sum give a scalar energy. Five variants differentiate this energy. DirectForce uses a separate vector readout. TwoLevelNoMeso assigns the intermediate slots to global pivots.

Eight additional channels localize a global projected mode with smooth spatial weights. These channels supply most of the prediction in the two development decompositions. They increase the effective rank and the work per site. Dense point clouds can be expensive even with linear storage. A pivot count alone does not describe the computational cost.

Differentiation holds the discrete choices fixed and estimates the screening gradient from the samples. A displaced structure can have a different layout. Use the measured energy residual when evaluating consistency. A low residual on three directions does not guarantee exact conservation along every path.

## Figures

These plates use Helvetica Neue. Each PDF is one vector page. The matching PNG is a 300 dpi rendering. See the [plate record](presentation/plates.json) for file identities.

| Plate | Light | Dark |
|---|---|---|
| 1 · Validation and errors by size | [PDF](presentation/plates/plate_1_all_regimes_accuracy_light.pdf) · [PNG](presentation/plates/plate_1_all_regimes_accuracy_light.png) | [PDF](presentation/plates/plate_1_all_regimes_accuracy_dark.pdf) · [PNG](presentation/plates/plate_1_all_regimes_accuracy_dark.png) |
| 2 · Conservation, extrapolation and spacing | [PDF](presentation/plates/plate_2_conservation_and_extrapolation_ablations_light.pdf) · [PNG](presentation/plates/plate_2_conservation_and_extrapolation_ablations_light.png) | [PDF](presentation/plates/plate_2_conservation_and_extrapolation_ablations_dark.pdf) · [PNG](presentation/plates/plate_2_conservation_and_extrapolation_ablations_dark.png) |
| 3 · Time and memory | [PDF](presentation/plates/plate_3_million_site_scaling_and_cost_light.pdf) · [PNG](presentation/plates/plate_3_million_site_scaling_and_cost_light.png) | [PDF](presentation/plates/plate_3_million_site_scaling_and_cost_dark.pdf) · [PNG](presentation/plates/plate_3_million_site_scaling_and_cost_dark.png) |
| 4 · Potential and force maps | [PDF](presentation/plates/plate_4_ribosome_and_million_site_fields_light.pdf) · [PNG](presentation/plates/plate_4_ribosome_and_million_site_fields_light.png) | [PDF](presentation/plates/plate_4_ribosome_and_million_site_fields_dark.pdf) · [PNG](presentation/plates/plate_4_ribosome_and_million_site_fields_dark.png) |
