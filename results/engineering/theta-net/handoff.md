# Θ-Net handoff

(c) 2026 Vlad-Andrei Pomirleanu

## Goal

Measure the spectral initialization, proper orientation, short-contact recovery and scaling under one frozen local protocol.

## Assumptions

The source archives and host signatures remain fixed. A uses unrestricted alignment. R1, R1-Scratch and R2 require proper rotations. D compares unsquared errors and checks squared-distance bounds separately. The independent sampling unit for the sequence bootstrap is one observed input.

## Result

The decision table has **55 PASS** and **13 FAIL**. It includes dependent decisions and earlier targets. These decisions are not independent experiments.

**Failed checks** include `a_prior`, `R1_hits`, `R1_excess`, `R1_grouped_hits`, `R1_grouped_excess`, `R1_rmsd`, `R1_rmsd_rank`, `R1_agreement`, `R1_agreement_rank`, `R1_mirror`, `scratch_best_hits`, `R2_rmsd_rank`, `R2_bond_rank`.

A has mean RMSD 4.266102 ± 0.011969 and agreement 0.483219 ± 0.002808. The RMSD rank is 1 of 11. D has mean relative distance error 0.2320219 ± 0.0001752. The distance rank is 1 of 11. The unified accuracy decision is PASS. The joint first-rank decision is PASS.

R1 has 0 grouped hits in 69 calls. The uniform expectation is 0.205. The grouped F1 is 0.00000. The entry calculation gives 0 hits in 205 calls against 0.742 expected. The mean reflection fraction is 45.10%.

R1-Scratch has 30 grouped hits in 3,628 calls. The uniform expectation is 8.395. The grouped F1 is 0.01206. The entry calculation gives 30 hits in 3,638 calls against 8.411 expected. The mean reflection fraction is 26.09%.

R2 has mean proper RMSD 1.17932 ± 0.00493 Å and bond MAE 0.014616 ± 0.000533 Å.

At N = 32,768, the median forward time is 641.896 ms. The median full update takes 2,404.331 ms. Peak step allocation is 8.2307 GB. The combined process limit uses a separate monitor.

The qualification passed 675 tests. The largest output and gradient errors were 5.86104211e-06 and 4.70481097e-06. 23 isolated processes completed. The replay changed 0 of 3009 predictions. The local schedule charged USD 0.00.

## Failed attempts and unresolved tests

The raw four-update transport exceeded capacity. The symmetric projection restored the bound. An uncorrected thin QR exceeded its projection tolerance on MLX CPU. A polar correction removed the leading defect. A common rounding exponent across four sheets changed a background coordinate. Separate exponents removed the dependence. Subtraction of two mean costs lost precision in the orientation vote. Factoring each difference before the reduction restored parity.

The failed registered conditions were A agreement, earlier target, Entry R1 hits, Entry R1 hits above uniform, Grouped R1 hits, Grouped R1 hits above uniform, R1 RMSD (Å), R1 RMSD (Å) rank, R1 agreement, R1 agreement rank, R1 reflection fraction, Grouped Scratch hits against best reference, R2 RMSD rank, R2 bond MAE rank.

## Evidence

The [results](RESULTS_THETA.md), [derivations](MATHEMATICS_THETA.md), [development log](research.md), [measurements](results/theta_measurements.json) and [inventory](RELEASE.sha256) give the complete record.

The source digest is `032786fef8f99c27d76af89895498ebcd0db8833601cc10cac75e506ee90b265`. The release preserves the locked schedule. Do not select a new checkpoint with these test observations.

## Replay

```sh
.cache/env/bin/python -B verify_release.py --replay
```

## Next test

Use new independent sequence groups. Register the orientation and sheet controls before fitting. Measure true contacts at recruitment and after relaxation separately. Compare the spectral blend and a zero-blend control on independent training folds. Keep the agreement criterion and record the RMSD at each checkpoint. Measure the angular and signed-volume residuals on a separate R2 training fold. Record bond error and proper RMSD together.

## R1 grouped stages

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| proposals | 17,556 | 42 | 42 | 17,514 | 38.6500 | 0.24% | 100.00% | 0.004773 | 0.004393 |
| live | 17,520 | 42 | 42 | 17,478 | 38.6135 | 0.24% | 100.00% | 0.004783 | 0.004397 |
| plaques | 287 | 42 | 4 | 283 | 0.6527 | 1.39% | 9.52% | 0.024316 | 0.003968 |
| reached | 50 | 42 | 0 | 50 | 0.1485 | 0.00% | 0.00% | 0.000000 | 0.003228 |
| final | 69 | 42 | 0 | 69 | 0.2050 | 0.00% | 0.00% | 0.000000 | 0.003693 |

## R1-Scratch grouped stages

| Scope | Calls | True pairs | Hits | False calls | Uniform hits | Precision | Recall | F1 | Uniform F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| proposals | 548,682 | 1,347 | 1,329 | 547,353 | 1,320.8905 | 0.24% | 98.66% | 0.004832 | 0.004803 |
| live | 95,097 | 1,347 | 303 | 94,794 | 281.7722 | 0.32% | 22.49% | 0.006283 | 0.005843 |
| plaques | 215 | 1,347 | 0 | 215 | 0.7413 | 0.00% | 0.00% | 0.000000 | 0.000949 |
| reached | 30 | 1,347 | 0 | 30 | 0.0935 | 0.00% | 0.00% | 0.000000 | 0.000136 |
| final | 3,628 | 1,347 | 30 | 3,598 | 8.3955 | 0.83% | 2.23% | 0.012060 | 0.003375 |
