# Laws mined from the lock atlas

Source: `../../qutrit-lock-atlas/data/atlas_50.csv`, 855 rows and 153 columns; 747 rows have nine labels and are used below. Generator: `mine_atlas.py`; full output in `mine_results.json`.

**Everything here is empirical.** Each inequality holds on these 747 rows by construction (the coefficients come from a linear program whose constraints are the rows). None is proved, and a fitted envelope with zero violations on its own training rows is not evidence that it holds elsewhere.

Notation: `D_*` largest triple Gram determinant; `a` the smallest, over triples, of the largest pairwise overlap amplitude (`min_triple_max_amp`); `C` mean of `cos(3·arg)` of the Bargmann triple products; `Z_2` the sum of squared partition weights; `κ_K` the condition number of the centred projector simplex. Hesse values: `D_* = 3/8`, `a = 1/2`.

## Lower envelopes

Form: `target ≥ base + Σ a_k (I_k − I_k(Hesse))`, maximising the mean bonus subject to no violation.

**Four-label lock, base 3/4.** The best two-invariant envelope:

`v_best_4subset ≥ 3/4 − 0.3584 (a² − 1/4) + 0.1824 (D_*² − 9/64)`

- mean slack 0.01347 over 747 rows; the bonus is non-negative on every row and is zero at Hesse;
- single invariants do much worse: `a²` alone has mean slack 0.03866 and a negative bonus on some rows; `D_*²` alone has mean slack 0.09239;
- near-equivalents with mean slack 0.024 to 0.026 use `(a, √D_*)`, `(a², D_*)`, `(a, D_*)`, `(a, log D_*)`.

Reading: the four-label value rises when some triple has small overlaps (`a` small) or large volume (`D_*` large); Hesse is the corner where both are worst.

**True threshold, base `v_H`.** The best envelope with a non-negative bonus on every row:

`v_true ≥ v_H − 0.00846 (log C − log C_H) + 0.004654 (√Z_2 − √Z_{2,H})`

- mean slack 0.06317: this is loose. `log C` alone gives 0.07042.
- Tighter fits exist (`log C` with `log κ_K`, mean slack 0.06046) but their bonus is negative on 8% of rows, so they do not express "Hesse is lowest".

No two-invariant law for `v_true` came close to tight. The atlas does not support a sharp low-complexity formula for the true threshold.

## Regime tree

Depth-3 regression tree on the raw invariants (target `v_true`, at least 20 rows per leaf):

| Regime | Rows | Min `v_true` | Min four-label | Min three-label | Three labels pass | Four labels pass |
|---|---:|---:|---:|---:|---:|---:|
| `a ≤ 0.2368`, `D_* ≤ 0.9909`, `a ≤ 0.1311` | 41 | 0.87103 | 0.98415 | 0.98390 | 100% | 100% |
| `a ≤ 0.2368`, `D_* ≤ 0.9909`, `a > 0.1311` | 143 | 0.83504 | 0.94254 | 0.92972 | 100% | 100% |
| `a ≤ 0.2368`, `0.9909 < D_* ≤ 0.9981` | 28 | 0.91457 | 0.99460 | 0.99454 | 100% | 100% |
| `a ≤ 0.2368`, `D_* > 0.9981` | 53 | 0.97025 | 0.99886 | 0.99886 | 100% | 100% |
| **`a > 0.2368`, `D_* ≤ 0.6883`, `κ_K ≤ 1.8323`** | **111** | **0.79313** | **0.78147** | **0.61982** | **8%** | **100%** |
| `a > 0.2368`, `D_* ≤ 0.6883`, `κ_K > 1.8323` | 28 | 0.81548 | 0.82976 | 0.77248 | 100% | 100% |
| `a > 0.2368`, `D_* > 0.6883`, `x_max ≤ 0.9685` | 260 | 0.82798 | 0.85601 | 0.82225 | 100% | 100% |
| `a > 0.2368`, `D_* > 0.6883`, `x_max > 0.9685` | 83 | 0.80083 | 0.83122 | 0.82735 | 100% | 100% |

**Two-regime summary.** On these rows one triple with its best basis passes 3/4 everywhere except the bold regime: no triple with small overlaps, no triple of large volume, and a well-conditioned simplex. That regime is the neighbourhood of the SIC family. There three labels pass on only 8% of rows and four labels pass on all 111, with minimum 0.78147.

Dominant strategy by regime: three-label key outside the bold regime; four-label tilted key inside it. The atlas has no column that isolates a pair-plane strategy or a certified near-Hesse ball as the best one in any regime.

## Thinly sampled zones

| Zone | Rows | Min `v_true` | Min four-label |
|---|---:|---:|---:|
| `D_*` in [0.36, 0.38) | 19 | 0.793128 | 0.781476 |
| `D_*` in [0.38, 0.40) | 15 | 0.793172 | 0.781529 |
| `D_*` in [0.40, 0.42) | 4 | 0.793280 | 0.782200 |
| `D_*` in [0.42, 0.44) | 6 | 0.795060 | 0.783596 |
| `D_*` in [0.44, 0.50) | 43 | 0.795145 | 0.781473 |
| `D_*` in [0.50, 0.70) | 59 | 0.797717 | 0.781475 |
| `D_*` in [0.70, 1.01) | 601 | 0.800835 | 0.831223 |

- Only 44 rows have `D_*` in [0.36, 0.44), and 10 in [0.40, 0.44). This is where both targets are lowest.
- 74 rows have four-label value below 0.80; 39 below 0.785. The lowest four-label values (0.78147) occur for `D_*` up to 0.70, not only at Hesse.
- 39 rows have `v_true` within 0.002 of Hesse.
- 17 rows have eight labels; 74 have at most seven.
- 80% of the nine-label rows have `D_* ≥ 0.70`, where nothing is close to the floor.

Targets for the expansion script: `D_*` in [0.38, 0.44]; low-margin four-label cones with `D_*` in [0.44, 0.70]; phased-SIC neighbourhoods; eight-label cones.
