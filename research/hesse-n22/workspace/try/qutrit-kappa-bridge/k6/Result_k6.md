# κ* bridge at k = 6: the two halves overlap on the evidence so far

**For six-ray subsets the passing cutoff is above the worst-case sparsification, in both the short and the longer runs.** This is floating-point evidence from unconverged optimisers, not a proof, and the same test at k = 5 reversed when run longer. Here the longer run did not reverse it.

## Side by side

| | Half 1: passing cutoff `κ_0(6)` | Half 2: worst case `κ_worst(6)` | Overlap? |
|---|---|---|---|
| Short runs | above 2.7 (lowest lock value 0.77917 at `κ* ≤ 2.7`) | at least 2.0694 | yes |
| Longer runs | above 2.7 (lowest lock value 0.76863 at `κ* ≤ 2.7`) | at least 2.1142 | **yes, gap about 0.6** |

For comparison: k = 4 fails by at least 0.75 and k = 5 by at least 0.07 (`../Result.md`).

## Hesse

- Smallest `κ*` over six-subsets is 2.0000, on the 12 subsets that are the complement of an affine line. Uniform weights are optimal there, so unequal weights do not lower it.
- The other 72 six-subsets have `κ* = 2.4534` (unweighted 2.6087).
- Seven rays do not improve on six: the best seven-subsets also have `κ* = 2.0000`.
- Six-label lock value on a `κ* = 2` subset: 0.79089.

## Half 2: worst-case sparsification

Maximum over nine-ray cones of the smallest `κ*` among the 84 six-subsets (`step2.py`).

- Short runs (2,500 evaluations, six valid starts): 2.0416 to 2.0694. Two starts failed on a relative path and were not rerun.
- Polish (5,000 evaluations, eight starts): 2.0432, 2.0840, 2.0921, 2.0994, 2.1044, 2.1069, 2.1113, **2.1142**.

Hesse (2.0000) is not the worst cone. The values are still creeping upward, by about 0.05 between the two passes.

## Half 1: passing cutoff

Minimum six-label lock value among six-ray sets with `κ* ≤ κ` (`step1.py`).

| `κ` | Short runs (3 restarts × 800) | Longer runs (3 restarts × 1,500, independent seeds) |
|---|---|---|
| 1.5 | 0.81960 | |
| 2.0 | 0.81316, 0.82722 | |
| 2.2 | 0.78445, 0.81184 | 0.78459, 0.78965, 0.80173 |
| 2.5 | 0.79412, 0.79521 | 0.77610, 0.77771, 0.78811 |
| 2.7 | 0.77917 | 0.76863, 0.77639 |

Every value is above 3/4. At the cap that matters, `κ ≤ 2.2`, the lowest value found is 0.78445, a margin of 0.034. At `κ ≤ 2.7` the margin is 0.019. The crossing of 3/4 was not located; it is above 2.7.

## How much weight this carries

- **What would break it:** a nine-ray cone whose every six-subset has `κ*` above the cutoff, or a six-ray set with `κ* ≤ 2.2` and lock value below 3/4. Half 2 would have to rise from 2.11 to beyond 2.7; Half 1 would have to drop by 0.034 at `κ = 2.2`.
- **Why caution is still due:** at k = 5 the first pass also looked like an overlap; longer runs lowered the cutoff from about 3.5 to below 2.66 and raised the worst case from 2.657 to 2.729. Here the longer runs moved the numbers by 0.01 to 0.05, in the unfavourable direction on both sides, without closing a gap of 0.6.
- **Not done:** an adversarial search aimed at the Half 1 minimisers' structure, the `κ_1` variant, and any exact certificate.

## What it would give if true

Two statements whose conjunction implies unrestricted `v_3 ≥ 3/4`:

1. every nine-ray cone contains six rays with `κ* ≤ 2.2`;
2. every six-ray set with `κ* ≤ 2.2` passes the six-label lock at 3/4.

Statement 2 lives on six rays modulo unitaries (16 real parameters) inside a compact region. Statement 1 is a sparsification bound for tight frames in dimension three. Neither is proved, and no argument for either is offered here.

Files: `hesse_k.py`, `step1.py`, `step2.py`, `step1_k6.log`, `step1_k6_long.log`, `step2_k6_all.log`, `step2_k6_polish.log`, and the JSON outputs alongside.
