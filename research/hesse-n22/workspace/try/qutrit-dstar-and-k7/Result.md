# D* island, single-triple threshold, and the k = 7 bridge

**Unrestricted `v_3 ≥ 3/4` is not proved here.** One half of the `k = 7` bridge is now a theorem with an elementary proof (`κ ≤ 2`, complex rays allowed). The other half has no proof; it survived the kill-test for the unrestricted lock and **failed** for the 56 explicit polar + pair bases.

Status labels: **exact** (rational arithmetic, `python3 -IS` from an empty directory), **float** (floating-point optimiser or SDP output). Nothing outside this folder was modified.

## Track 2: the k = 7 bridge

### Statement 1 (exact, proved)

**Theorem.** Let `A_i = c_i P_i` (`i = 1..9`) be rank-one positive matrices on `C³` with `Σ A_i = I`. Then some pair has `λ_max(A_i + A_j) ≤ 1/2`. So the other seven rays, with inherited weights, satisfy `(1/2) I ⪯ I − A_i − A_j ⪯ I`: condition number at most 2.

Proof, with `x_ij = tr(P_i P_j)` and `h_ij(x) = x² − (c_i + c_j) x + c_i c_j (1 − x_ij)` (its roots are the two non-zero eigenvalues `l1 ≥ l2` of `A_i + A_j`):

1. Compressing `Σ A_j = I` by `I − P_i` gives `Σ_{j≠i} c_j (1 − x_ij) = 2`. Hence `Σ_{j≠i} h_ij(1/2) = (1 − 3c_i)/2`.
2. Take `i` with the smallest weight, so `c_i ≤ 1/3`. The sum is non-negative, so some `j` has `h_ij(1/2) ≥ 0`, that is `(1/2 − l1)(1/2 − l2) ≥ 0`.
3. `h_ij(c_i) = −c_i c_j x_ij ≤ 0`, so `l2 ≤ c_i ≤ 1/3 < 1/2`.
4. Therefore `1/2 − l1 ≥ 0`.

- The constant is sharp: on Hesse every pair has eigenvalues 1/2 and 1/6.
- Averaged form, also checked exactly: the mean of `det(xI − S_T)` over the 36 pairs is `x(x − 1/2)(x − 1/6)`.
- **Complex-vector question for Marcus–Spielman–Srivastava.** Not needed at `k = 7`: the proof above uses no interlacing theorem and works over `C`. I did not check the complex case of their Theorem 5.4; it stays open for the `k = 6` bound 2.753 in `../qutrit-k6-bridge-proof/`.

~~~sh
python3 -IS verify_k7_statement1.pyz
~~~

SHA-256 of `verify_k7_statement1.pyz` begins `38bc2119`. It checks identities (1) and (3), the averaged polynomial, and the constructive rule on Hesse (in `Q(√−3)`) and on a rational three-basis frame with five weight choices.

### Statement 2 at `κ* ≤ 2` (float, not proved)

Statement 2: every seven-ray set with `κ*(Q) ≤ 2` passes the seven-label lock at 3/4.

**(a) Unrestricted seven-label lock: survives.**

| Cap on `κ*` | Lowest value found | Where |
|---|---:|---|
| 2.0 | 0.79312 | Hesse seven-subset, `κ* = 2.0000` exactly |
| 2.0 | 0.79495 | by-product of the 56-basis search, `κ* = 1.9943` |
| 2.0 | 0.80164 to 0.82434 | `k7_kill.py`, 8 seeds, 3 restarts × 600 evaluations |
| 2.5 | 0.76758 | `k7_kill.py`, `κ* = 2.4750`; 8 seeds 0.76758 to 0.80188 |
| 2.5 | 0.77134 | by-product of the 56-basis search |

- No seven-ray set with `κ* ≤ 2` below 3/4 was found. Margin 0.043 at the Hesse subset.
- `k7_kill.py` at cap 2.0 did not reach the Hesse value 0.79312, so those runs are not converged floors. At `k = 6` an unconverged run hid a failure 0.05 higher in `κ`; the same caution applies.
- The crossing `κ_0(7)` was not located. It is above 2.475 on this evidence.

**(b) 56 explicit bases (35 polar triples + 21 pair bases, weights and labels optimised): fails.**

| Cap on `κ*` | Lowest 56-basis value | `κ*` there | Unrestricted lock there | All eight starts |
|---|---:|---:|---:|---|
| 2.0 | **0.71216** | 1.9943 | 0.79495 | 0.71216, 0.71777, 0.72717, 0.72888, 0.75793, 0.76013, 0.76514, 0.77417 |
| 2.5 | 0.69177 | 2.4992 | 0.77134 | 0.69177 to 0.73706 |

- Four of eight starts at cap 2.0 end below 3/4.
- Re-solved at the lowest point with Clarabel and SCS (`lib56_check.py`): feasible at `v = 0.710`, infeasible at 0.715, same slack from both solvers. Not a solver artefact.
- At that point the `κ*` weights put zero on one ray: it is a six-ray set with `κ* < 2` plus a free seventh ray.
- On Hesse seven-subsets the library is enough: 56 bases 0.79309, the 35 polar bases alone 0.79309, unrestricted 0.79312.
- On the unrestricted kill-test minimisers at cap 2.0 the library gives 0.78308 to 0.80249 and stays above 3/4. The failure needs a search aimed at the library.

`library_value` bisects to about 1.2e-4.

### Track 2 verdict

| | Proved | Numerical |
|---|---|---|
| Statement 1: every nine-ray tight frame has seven rays with `κ ≤ 2` | **yes, exact, complex rays** | sharp on Hesse |
| Statement 2, unrestricted lock | nothing | holds in every run; lowest 0.79312 |
| Statement 2, 56 explicit bases | **false** (float counterexample 0.71216) | |

A proof of Statement 2 cannot go through the closed-form polar + pair library. It needs the tilted bases, and no formula for them is known.

## Track 1: the D* island and the single-triple threshold

### Island in `atlas_10k.csv` (float data, exact counts)

9,660 rows. 3,139 fail 3/4 with three labels (near_hesse_D 2,500, hostile_four 550, low_margin 89). None fails with four labels.

| Quantity over the 3,139 failing rows | Range |
|---|---|
| `D_*` | 0.392022 to 0.563760 |
| `min_triple_max_amp` | 0.399657 to 0.500856 |
| weights | 0.147 to 0.546 |
| `κ_K` | 1.000125 to 2.230843 |
| `x_max` | at most 0.649463 |
| `e_3(c)` | 2.97195 to 3.11111 |
| best four-label value | at least 0.781494 |
| `v_true` | at least 0.793317 |

- Rows with `D_* ≥ 0.60`: 5,794, none fails; lowest three-label value 0.77344.
- Rows with `D_* ≥ 0.55`: 23 fail.
- `D_*` alone does not separate: 326 passing rows have `D_*` in [0.5068, 0.5638].

These are bounds of a sample, not of the true failing set. 340 planned frames are missing, mostly near-collision and skewed zones.

### Largest determinant of one triple that fails 3/4 (float)

| Bases allowed on the triple | Largest failing determinant found | Runs |
|---|---:|---|
| polar basis only | 0.70034 | proved sharp value `7889/11264 = 0.70037` (`../qutrit-ramsey-harmonic/ramsey/`) |
| polar + 3 pair bases | 0.6512 | 4 runs: 0.6145, 0.6346, 0.6511, 0.6512; not converged |
| unrestricted three-label lock | **0.63240** | 6 runs: 0.63223 to 0.63238; one-parameter solve 0.632396 |

- Unrestricted extremal triple: amplitudes (0.0026, 0.0032, 0.6063), that is two rays with overlap `t` and a third ray orthogonal to both. On that one-parameter family the lock value crosses 3/4 at `t_0 = 0.606303`, so `D_0 = 1 − t_0² = 0.632396` (`pair_plus_one.py`).
- `D_0` is not `√(2/5) = 0.632456`. No closed form was identified.
- On that family at the optimum: the two paired labels have zero bias and equal leakage `s`; the orthogonal label has leakage `s/2` and bias `s/2`.
- Polar + pair bases on the family at `t_0`: 0.73486. Polar only: 0.69285.
- **No exact certificate** for the unrestricted or the polar + pair threshold. Only the polar value is proved.

### Rigidity

`Σ_T c_i c_j c_k D_T = 1` (Cauchy–Binet). With `Σ c_i = 3`, `e_3(c) ≤ 84/27`, so every frame has a triple with `D_T ≥ 27/84 = 0.3214`. A frame with every `D_T < D_0` needs only `e_3(c) > 1/D_0 = 1.581`. That excludes very skewed weights and nothing else.

Consequence: a single-triple theorem `D_T ≥ 0.6324 ⇒ pass` would cover the 5,395 atlas rows with `D_* ≥ 0.6324` and none of the island (`D_* ≤ 0.5638`, weights near uniform, `e_3 ≥ 2.97`). The island needs four labels.

## Not done

- Exact proof or interval certificate of the unrestricted single-triple threshold.
- Closed form for `t_0`.
- Longer unrestricted kill-test at `k = 7`; location of `κ_0(7)`.
- Tilted-basis library at `k = 7`.

## Files

- `verify_k7_statement1.py`, `verify_k7_statement1.pyz`
- `k7_kill.py`, `k7_kill_2.0.log`, `k7_kill_2.5.log`, `k7_kill_2.0.json`, `k7_kill_2.5.json`
- `lib56.py`, `lib56_fixed.json`, `lib56_adv_2.0.log`, `lib56_adv_2.5.log`, `lib56_adv_2.0.json`, `lib56_adv_2.5.json`, `lib56_check.py`
- `mine_island.py`, `island.json`
- `triple_threshold.py`, `triple_threshold.json`, `triple_pair.py`, `triple_pair.json`, `pair_plus_one.py`
- `lock.py`, `kappa.py`, `pullback.py`: copies from earlier folders
