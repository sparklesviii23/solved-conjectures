# Spectral-sparsification bridge: falsified for k = 4 and k = 5

**The bridge does not close.** For both subset sizes the worst-case sparsification over nine-ray cones exceeds the passing cutoff. `κ*` alone is not a sufficient statistic for the k-label lock. The cones that break the bridge still pass the true lock comfortably, so this says nothing against `v_3 ≥ 3/4`; it rules out this proof architecture.

Everything except the last section is floating point (Clarabel SDPs, CMA-ES).

## Verdict table

| | Half 1: passing cutoff `κ_0(k)` | Half 2: worst case `κ_worst(k)` | Overlap? |
|---|---|---|---|
| k = 4 | at most 2.98 (a four-ray set with `κ* = 2.9838` has lock value 0.73325); about 2.7 by interpolation | at least 3.7321 (Hesse) | **No.** Gap at least 0.75 |
| k = 5 | at most 2.6564 (a five-ray set with `κ* = 2.6564` has lock value 0.74768) | at least 2.7289 (`worst_cone_k5.npy`) | **No.** Gap at least 0.07 |

Both bounds are one-sided in the unfavourable direction: a longer search can only lower `κ_0` and raise `κ_worst`.

## Step 0: `κ*` does separate subsets inside a given cone

| Set | `κ*` | `κ_1` | Lock value |
|---|---:|---:|---:|
| Hesse passing four-subsets (54) | 3.7321 | 3.7321 | 0.78148 |
| Hesse failing four-subsets (72) | 5.8284 | 6.1713 | 0.69971 |
| Hesse five-subsets with one affine line (72) | 2.6667 | 3.1244 | 0.7910 |
| Hesse five-subsets with two affine lines (54) | 3.7321 | 3.7321 | 0.7816 |
| Hostile-phase failing set (box 0.50/0.20) | 5.6387 | 5.6408 | 0.71208 |
| Hostile-phase failing set (box 0.55/0.20) | 6.8432 | 7.0410 | 0.66273 |
| Dodging cone, three best four-subsets | 2.95 to 3.07 | 3.00 to 3.17 | 0.818 to 0.823 |

On the dodging cone all 126 four-subsets split with no overlap: passing ones have `κ*` in [2.710, 4.503], failing ones in [4.543, ∞). So within one cone `κ*` ranks subsets well, sees the Bargmann phases and tolerates one large overlap. That was the reason to run Steps 1 and 2.

## Step 1: the cutoff is lower than Step 0 suggested

Minimum lock value among k-ray sets with `κ* ≤ κ` (`step1.py`).

k = 4, four restarts of 800 evaluations per cap:

| `κ` | 1.5 | 2.0 | 2.5 | 3.0 | 3.5 | 4.0 | 4.5 | 5.0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum value | 0.84070 | 0.80005 | 0.76680 | 0.73325 | 0.71223 | 0.68359 | 0.65576 | 0.63628 |

k = 5, first pass (three restarts of 450 evaluations):

| `κ` | 1.5 | 2.0 | 2.25 | 2.5 | 2.67 | 3.0 | 3.5 | 4.0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum value | 0.83550 | 0.82517 | 0.80745 | 0.79822 | 0.79207 | 0.76497 | 0.75083 | 0.70483 |

k = 5, longer pass (four independent runs per cap, three restarts of 1,500 evaluations each):

| `κ` | Four minima |
|---|---|
| 2.67 | 0.74768, 0.74973, 0.75002, 0.75281 |
| 3.0 | 0.72974, 0.73010, 0.73193, 0.75808 |

The first pass for k = 5 was badly unconverged: it suggested a cutoff near 3.5. The longer pass puts a failing set at `κ* = 2.6564`. Four-ray sets with `κ*` near 3 fail at 0.733 while Hesse's four-subsets with `κ* = 3.7321` pass at 0.781, which is the direct evidence that `κ*` does not determine the lock value.

Not done: the `κ_1` version of Step 1, the spark guard, and the whitening-transfer bound.

## Step 2: Hesse is not the worst cone for k = 5

Maximum over nine-ray cones of the smallest `κ*` among five-subsets (`step2.py`).

- First pass (eight starts, 2,500 evaluations): 2.4337 to 2.6566, all below Hesse's 2.6667.
- Polish (eight starts, 5,000 evaluations): two Hesse starts returned to 2.6639 and 2.6646; five others exceeded Hesse: 2.6817, 2.6984, 2.7039, 2.7062, **2.7289**.

So Hesse is not extremal for five-subset sparsification, and `κ_worst(5) ≥ 2.7289`.

For k = 4 no search was needed: Hesse gives 3.7321, already above the cutoff. The restriction to cones without a blue triple was not run; Hesse has no blue triple (its smallest triple max-amplitude is 1/2), so it would not change the k = 4 verdict.

## The cone that breaks the k = 5 bridge is easy for the true lock

On `worst_cone_k5.npy` (`worst_check.py`):

- all 126 five-subsets pass the true five-label lock at 3/4, with `κ*` from 2.729 to 4.165;
- the best five-subset has `κ* = 2.8466` and lock value 0.82114;
- the full nine-label lock value is 0.83286.

So on this cone a five-subset with `κ* = 4.165` passes, while elsewhere a five-ray set with `κ* = 2.6564` fails.

## What would be needed

A statistic of a k-ray set that bounds its lock value from below must distinguish Hesse four-subsets (`κ* = 3.7321`, pass) from generic four-ray sets with `κ* ≈ 3` (fail). `κ*` measures how close the set is to a tight frame under reweighting; the lock also depends on how the rays sit relative to each other at fixed `κ*`. For k = 5 the miss is narrow (2.6564 against 2.7289), so a second invariant alongside `κ*` might be enough; none was identified here.

## Exact

`verify_kappa_bridge.pyz` checks, in `Q(√−3)`: the Hesse SIC has 12 dependent triples; 72 five-subsets contain exactly one and 54 contain two; on each of the 72, weights (1,1,1,2,2) give `(3/2) I ⪯ S ⪯ 4 I` with both bounds attained, so `κ* ≤ 8/3`. Optimality of 8/3 is float.

~~~sh
python3 -IS verify_kappa_bridge.pyz
~~~

Files: `kappa.py`, `step0.py`, `step1.py`, `step2.py`, `worst_check.py`, `hesse5.py`, `lock.py` (copy of the unrestricted lock SDP); outputs `step1_k4_star.json`, `step1_k5_star.json`, `step1_k5_star_long.json`, `step1_k5_long.log`, `step2_k5_all.json`, `step2_k5_all.log`, `step2_k5_polish.json`, `step2_k5_polish.log`, `worst_cone_k5.npy`.
