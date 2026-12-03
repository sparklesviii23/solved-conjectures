# Tangent key for the unrestricted qutrit lock

**No proof of the unrestricted 3/4 statement, and no analytic path past the global wall.** What this run gives: an unrestricted solver for the lock, clear answers on the two prototype keys, and one new reduction suggested by the data (the four-label lock) that survived a first adversarial test.

Status labels: **exact** (rational arithmetic, `verify_tangent_key.pyz`), **proved** (short argument below), **float** (floating-point SDP or optimiser output). Almost everything here is float.

## The lock, as used

For rays `ψ_i` with `K_i = I − P_i`, a mixture `N` of labelled orthonormal bases passes at `v` when, for every label with `t_i = tr N_i > 0`,

`s_i + |b_i| ≤ 2(1−v)/3`, where `K_i N_i K_i = (t_i/2)(s_i I + b_i·σ)` on the tangent plane.

- The constants are exact: `1/6` at `v = 3/4`, and `0.137913 < (5 − 4cos(π/9))/9 < 0.137915` at `t_3`. The identities `|v_i(u)| = s_i(u)` for one column and `λ_max = (s + |b|)/2` are exact.
- **Rank-one reduction (proved).** The equivalence in `../qutrit-three-quarters-nullstellensatz/System.md` is for nine-label measurements of any rank. Restricting to rank-one rays loses nothing: an extreme measurement has `Σ rank(E_i)² ≤ 9`, hence at most nine rank-one pieces in total; if `E_i` is split into rays `ψ'`, `ψ''` and the split cone has a passing mixture, merging the two labels passes for `E_i`, because `ker E_i` lies in both `ψ'^⊥` and `ψ''^⊥` and the two leakage bounds add.
- `lock.py` solves the lock over **all** labelled bases: mixtures are sums of unit-trace three-outcome blocks on label triples, (1,2)-trace blocks on ordered pairs and one-label blocks; each 2×2 leakage condition is a second-order cone; the value is found by bisection.

By the equivalence, `v_3` is the infimum of this lock value over nine-ray cones.

## Prototype A: zero bias

**Zero bias is free on every frame tested (float).** `keyA.py`, unrestricted bases:

| Frame | Lock value | Zero-bias lock value | Active labels at the free optimum |
|---|---:|---:|---:|
| Hesse | 0.79313 | 0.79313 | 9 |
| `relabel_low_frame` | 0.84754 | 0.84754 | 7 |
| 0.74725 frame | 0.85183 | 0.85183 | 6 |
| Two-pair record | 0.90856 | 0.90855 | 5 |
| Random cone 0 | 0.97219 | 0.97218 | 6 |
| Random cone 1 | 0.94407 | 0.94407 | 8 |

- At the free optimum every active label already has `|b_i| ≤ 0.0015`, and all active labels share one value of `s_i` (0.1379 on Hesse, 0.1016, 0.0988, 0.0610 on the next three).
- So optimal simulators are naturally zero-bias; no trade-off between bias and `s_i` showed up.
- Not proved, and I do not see a proof. In the dual, zero bias lets the adversary use indefinite costs on the tangent plane, which is a strictly larger family; equality of the two values is a real statement, observed on six frames only.
- Not done: the zero-bias problem on the 120-basis library and an adversarial search of the zero-bias value. With all bases Hesse is far below every other frame tested, so the earlier hard frames are not hard for the lock.

**Why zero bias is natural: tangent tight-frame inheritance (exact).** If `Σ_j c_j P_j = I` then for each `i`, `Σ_{j≠i} c_j K_i P_j K_i = K_i`. The other rays, projected to the tangent plane at `ψ_i`, form a tight frame of that plane with the cone weights. Checked exactly on Hesse and on a rational unequal-weight cone. This is the place the cone condition enters a tangent plane; it is a one-line identity, not a proof of zero bias.

## Prototype B: dropping labels

**Very few labels are needed (float).** `keyB.py`, greedy removal while the value stays at least 3/4:

| Frame | All nine | Fewest labels found | Value there |
|---|---:|---:|---:|
| Hesse | 0.79312 | 4 | 0.78148 |
| `relabel_low_frame` | 0.84753 | 3 | 0.76729 |
| 0.74725 frame | 0.85182 | 3 | 0.78140 |
| Two-pair record | 0.90855 | 3 | 0.90474 |
| Random cone 0 | 0.97218 | 3 | 0.97192 |

- On Hesse any single label can be dropped at no cost, and six labels still give 0.79312; five give 0.79097.
- Every other frame passes 3/4 with one triple and its best basis.
- No obstruction forcing all nine labels to stay active was found.

## New key: the four-label lock

**Statement (conjecture).** Every nine rays whose projectors have the identity in their cone contain four rays for which the lock restricted to those four labels is feasible at `v = 3/4`.

It implies the unrestricted 3/4 statement, since unused labels may have `t_i = 0`. The four-label lock value is a function of four rays modulo unitaries, an 8-parameter space instead of 28.

Hesse (float, `hesse4.py`):

| Four-label subsets of Hesse | Count | Lock value | Margin at 3/4 |
|---|---:|---:|---:|
| No three on an affine line of `F_3²` | 54 | 0.78148486 | +0.007871 |
| Containing an affine line | 72 | 0.69971208 | −0.012893 |

On a line-free subset the optimum has `t_i = 3/4`, `s_i = 0.14568`, `|b_i| = 0` at all four labels. No Hesse triple passes (best triple margin −0.04339), so three labels are not enough in general.

Adversarial test (float, `key4_attack.py`): minimise over nine-ray cones the larger of the best triple margin and the best four-subset margin at 3/4. Eight CMA-ES runs of 500 evaluations from perturbed Hesse, a phased SIC, the two low frames, random and clustered cones.

| Start | Minimum margin | Full lock value at that cone |
|---|---:|---:|
| Hesse (two runs) | +0.01141, +0.01328 | 0.81186, 0.82645 |
| Phased SIC | +0.01230 | 0.81747 |
| 0.74725 frame | +0.01785 | 0.84750 |
| `relabel_low_frame` | +0.01868 | 0.85538 |
| Random (two runs) | +0.01972, +0.02382 | 0.86475, 0.85818 |
| Clustered | +0.02468 | 0.86566 |

No cone with negative margin was found. The runs are short and far from converged, and none got below the margin of Hesse itself (+0.007871). So the lowest value seen for this key is Hesse, with four-label value 0.78148.

**How it scored.** It survived this first test. It is supported by eight short runs, not by a theorem, and it is not a proof strategy yet: it replaces a 28-parameter existence statement by an 8-parameter function plus a covering statement ("some four of the nine rays land in the good region"), and the covering statement has no argument. The Ramsey squeeze of `../qutrit-ramsey-harmonic/ramsey/Ramsey-clique.md` failed for triples because Hesse has no good triple; with four labels Hesse does have good subsets, so a combinatorial covering argument is not ruled out for the same reason.

## Verdict

1. **Prototype A.** Zero bias cost nothing on six frames with all bases, and optimal simulators are zero-bias on their own. Unproved; adversarial test not run.
2. **Prototype B.** Three or four active labels sufficed for 3/4 on every frame tested, Hesse included.
3. **New key.** The four-label lock: 54 of Hesse's 126 four-subsets pass at 0.78148, and no cone failing it was found in eight short searches.
4. **Path past the wall.** Not found. The missing piece is a covering statement for four-ray subsets, and a description of the 8-parameter region where the four-label lock passes.

## Files

- `lock.py` (unrestricted lock SDP), `keyA.py`, `keyB.py`, `key4.py`, `hesse4.py`, `key4_attack.py`; outputs `keyA.json`, `keyB.json`, `key4_attack.json`, `key4_attack.log`.
- `verify_tangent_key.py` and `verify_tangent_key.pyz`: exact checks of the inheritance identity, the rank-one shadow identity, the eigenvalue identity and the lock constants.

~~~sh
python3 -IS verify_tangent_key.pyz
~~~
