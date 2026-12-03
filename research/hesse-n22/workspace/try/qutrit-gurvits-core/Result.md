# Minimal core of the Parseval–Gurvits inequality

**Unrestricted `v_3 ≥ 3/4` is not proved here.** Two extremal values are now exact theorems with a `python3 -IS` certificate. Everything about survival across frames is floating point (Clarabel SOCP inside CMA-ES): searches, not proofs. Nothing outside this folder was modified.

Status labels: **exact** (rational arithmetic in number fields, `python3 -IS` from an empty directory), **float**.

Setting: `Σ c_i P_i = I_3`, `w_T = c_i c_j c_k D_T`, `Y_i ⪰ 0`, `Y_i P_i = 0`, `r(frame, UB) = max_Y Σ_T w_T UB(T; Y) / Σ c_i tr Y_i`, `v_crit = 1 − 3r`, pass at 3/4 iff `r ≤ 1/12`.

Short answers:

1. **Exact.** Flagged tetrahedron: `r = (4 − √6)/20`, `v_crit = (8 + 3√6)/20`, for G1+ and every stripped core. Hesse: `r = (1 − t_3)/3` for F1, and for every bound between the exact optimum and F1. Flagged trine (`n = 4`) as a bonus: `r = (5 − 2√3)/26`.
2. **Float.** `Core-4 = min(F1_polar, L_i, L_j, L_k)` survives `n = 4..9` with the same worst case and the same value as G1+ (0.76742). `Core-3` fails from `n = 6`, `Core-9` fails at `n = 9`, every no-`min` combination tested fails.
3. The cleanest target is **Core-4**: one polar basis and three basis-free two-by-two formulas, no Löwdin bases, no polar Givens.

## 1. Exact certificates

~~~sh
python3 -IS verify_extremals.py
~~~

SHA-256 begins `a25d7313`. 934 checks, about 2 seconds, passes from an empty directory. Six mutations (values shifted by 1e-9 to 1e-12, mixture weight, Löwdin coefficient, `Λ_T` scaled) are each rejected.

Arithmetic: `Q(√2, √3, i)` and `Q(cos(π/18), i)` as quotient rings `Q[x]/(m)`. Equalities are ring identities. Signs of non-zero elements come from rational interval evaluation at the isolated real root.

### Theorem A (exact): flagged tetrahedron, `n = 5`

Rays `e_1`, `(1, √2 ω^k, 0)/√3` with weight 1/2, flag `e_3` with weight 1. Six weighted triples `{a, b, flag}`, all `D_T = 2/3`.

`r = (4 − √6)/20` for G1+, Core-3, Core-4, Core-6 and Core-9.

**Dual point.** `Y_a = p (Π_E − P_a) + q |e_3><e_3|` on the four tetrahedron rays, `Y_flag = 0`, with `E = e_3^⊥`, `q = (4 − √6)/20`, `p = 1/2 − q = (6 + √6)/20`.

- All 12 branches of G1+ are `≥ q` on every triple: 10 tight, 2 slack (the two slack ones are the anchored-at-`a` and anchored-at-`b` Givens in the plane containing the anchor and the flag, value `p/3`).
- In closed form, with `s = 1 − √(1 − t²)` and `t² = 1/3` the pair overlap: `L_flag = p s`, `L_a = L_b = min(p t², q)`, polar Givens `= p s`. The optimum balances `p s = q`, so `r = s / (2(1 + s))`.

**Primal mixture** on each triple `{a, b, flag}`, with triple weights `w_T`:

| Weight | Basis (label ← vector) | Instance of |
|---|---|---|
| `1 − 2q` | polar basis `(l_a, l_b, e_3)` | `L_flag`, polar Givens `(a,b)`, anchored-at-flag; Givens angle 0 |
| `q` | `a ← ψ_a`, `b ← e_3`, `flag ← a'` | `L_a`; Givens angle `π/2` from the anchored basis `(ψ_a, a', e_3)` |
| `q` | `a ← e_3`, `b ← ψ_b`, `flag ← b'` | `L_b`; Givens angle `π/2` |

Here `a'` is the direction of `P_a^⊥ ψ_b`. The lock `K_i N_i K_i ⪯ q c_i K_i` holds with **equality** on all five rays. So the mixture reaches `v = (8 + 3√6)/20` and no more.

### Theorem A′ (exact): flagged trine, `n = 4`

Same statement and proof with `t² = 1/4`: `r = (5 − 2√3)/26`, `v_crit = (11 + 6√3)/26 = 0.82278`. Again 10 tight and 2 slack branches per triple, lock tight on all four rays.

### Theorem B (exact): Hesse, `n = 9`

`r = (1 − t_3)/3`, `t_3 = (1 + 4cos(π/9))/6`, for F1, F4, G1, G1+, Core-4, Core-6 and the exact per-triple optimum.

- **F1 is constant in `Y`.** With `u^T` the polar basis of triple `T`: `K_i (Σ_{T∋i} w_T |u_i^T><u_i^T|) K_i = ((1 − t_3)/9) K_i` on all nine rays. So `Σ_T w_T F1(T; Y) = ((1 − t_3)/3) Σ c_i tr Y_i` for every `Y`.
- **Polar is optimal at the isotropic `Y`.** For each of the 72 weighted triples, `Λ_T = Σ_a P_a |u_a><u_a|` is Hermitian and `Λ_T ⪰ P_a`. Hence no basis beats the polar one at `Y_i = K_i`, and the exact optimum has the same `r`.
- The polar bases are exact: `G/2` has eigenvalues `cos²` of 10°, 50°, 70°, and `G^{1/2} = √2 (e_1 G/2 + e_3)(G/2 + e_2)^{-1}` with `e_1 = 2cos(π/18)`, `e_2 = 2cos²(π/18) − 3/4`, `e_3 = √3/8`.
- Core-3 and Core-9 are not covered: they do not contain the polar basis, and they fail on Hesse (float: 0.68119 and 0.73642).

## 2. Stripped cores (float)

**Branch activity at the G1+ saddle** (`audit.log`; dual weight is the primal mixture weight).

| Frame | Polar Givens | Anchored, plane without anchor (`L`) | Anchored, plane with anchor | Tight branches per triple |
|---|---:|---:|---:|---|
| Hesse | 1.000 | 0 | 0 | 3 (the polar ones) |
| atlas X01-01550 | 1.000 | 0 | 0 | 1 to 2 |
| flagged tetrahedron | 0.315 | 0.262 | 0.423 | 10 |
| flagged trine | 0.329 | 0.226 | 0.445 | 10 |

On the two flagged frames the split is not unique (10 branches tie); Theorem A shows `L` plus the plain polar basis is enough. On Hesse-like frames only the polar start is used.

**Survival table.** Joint Parseval adversary, 8 seeds per `n` (Hesse, tetrahedron, trine, perturbed tetrahedron, previous G1+ and G1 maximisers, random). Budget 5,000 evaluations for Core-4, Core-6, Lin; 1,500 for Core-3, Core-9. Entries: worst `r` / `v_crit`.

| Bound | `n = 4` | `n = 5` | `n = 6` | `n = 7` | `n = 8` | `n = 9` | Verdict |
|---|---|---|---|---|---|---|---|
| Core-3 `min(L_i, L_j, L_k)` | 0.060933 / 0.81720 | 0.080087 / 0.75974 | 0.089913 / 0.73026 | 0.098531 / 0.70441 | 0.099793 / 0.70062 | 0.106583 / 0.68025 | **broken**, `n ≥ 6` |
| Core-4 `min(P, L_i, L_j, L_k)` | 0.059073 / 0.82278 | 0.077526 / 0.76742 | 0.077516 / 0.76745 | 0.077513 / 0.76746 | 0.077507 / 0.76748 | 0.077490 / 0.76753 | **survives**, 48 of 48 |
| Core-6 (3 polar Givens + 3 `L`) | 0.059073 / 0.82278 | 0.077526 / 0.76742 | 0.077518 / 0.76745 | 0.077517 / 0.76745 | 0.077503 / 0.76749 | 0.077490 / 0.76753 | survives, 48 of 48 |
| Core-9 (anchored × 3 planes) | 0.059073 / 0.82278 | 0.077526 / 0.76742 | 0.077516 / 0.76745 | 0.081821 / 0.75454 | 0.082081 / 0.75376 | 0.087861 / 0.73642 | **broken** at `n = 9` (Hesse) |
| G1+ (12 branches, previous folder) | 0.059073 / 0.82278 | 0.077526 / 0.76742 | 0.077515 / 0.76745 | 0.077505 / 0.76749 | 0.077503 / 0.76749 | 0.077443 / 0.76767 | survives |

- Core-4, Core-6 and G1+ have the same worst frame (flagged tetrahedron, exact value by Theorem A) at every `n ≥ 5`. Dropping the polar Givens steps and the Löwdin bases costs nothing at the worst case.
- Core-4 is weaker than G1+ away from the worst case. Atlas 1-in-10 (966 frames): Core-4 0 failures, worst 0.78723 (X01-01040), median 0.79512; Core-6 0 failures, worst 0.79019, median 0.80403.
- Core-3 on Hesse alone: 0.68119. The Gurvits average does not rescue it.

**No-`min` combinations** (`smooth.log`, `screen1.log`). Evaluated on a fixed pool of 195 frames (three named frames and the 192 saved maximisers of the previous folder). No search was needed: all fail on the pool.

| Rule | Worst `v_crit` on the pool | Frames failing 3/4 |
|---|---:|---:|
| `θ P + (1−θ)/3 (L_i + L_j + L_k)`, best constant `θ` (0.65 to 0.75) | 0.678 | 51 of 195 |
| same, `θ` chosen freely per frame | 0.68263 | 51 |
| `θ = clip(a + b D_T, 0, 1)`, best of a 13 × 17 grid | 0.68195 | at least 133 |
| `min_s (θ P + (1−θ) L_s)`, `θ = 0.5` | 0.73496 | 6 |

- By minimax, for every frame fixed per-triple weights with the value of Core-4 exist (the dual solution). What fails is any simple rule for them.

**Linearised cores: replace the square root in `L_a` by fixed directions** (Part 3.1). Each `L_a` is replaced by fixed bases that contain `ψ_a`: `e_b` the direction of `P_a^⊥ ψ_b`, `n_ab ⟂ ψ_a, ψ_b`, and both label assignments. Every branch is then linear in `Y`.

| Bound | `n = 4` | `n = 5` | `n = 6` | `n = 7` | `n = 8` | `n = 9` | Verdict |
|---|---|---|---|---|---|---|---|
| Lin-13 (polar + 12 fixed bases) | 0.81577 | 0.76255 | 0.76245 | 0.76116 | 0.75938 | 0.75066; polished 0.75053 | survives by 0.2%: **unsettled** |
| Lin-7s (polar + 6 swapped: `a ← ψ_a`, `c ← e_b`, `b ← n_ab`) | 0.75945 | 0.73495 | 0.73043 | 0.72821 | 0.72676 | 0.72692 | **broken**, `n ≥ 5` |
| Lin-7n (polar + 6 natural: `b ← e_b`, `c ← n_ab`) | | | | | | | broken on the pool (0.69897, 110 of 195) |
| Lin-12 (no polar) | | | | | | | broken on the pool (0.62500, 151 of 195) |

- Lin-13 falls with `n` and its margin at `n = 9` is 0.0005 in `v`. `n ≥ 10` was not tested. Do not build on it.
- Atlas 1-in-10: Lin-13 0 failures (worst 0.78460); Lin-7s 0 failures (worst 0.75887). The atlas does not see the Lin-7s failure.
- So the square root in `L_a` cannot be dropped for free: it buys the margin from 0.7505 to 0.7674.

## 3. `n = 4` warmup and the `4 → 5` jump

**The family is a simplex (derivation, not machine-checked).** Four rays form a Parseval frame iff the Gram matrix of `√c_i ψ_i` is `I − |z><z|` with `z` a unit vector of `C⁴`. Phases are a gauge, so with `x_i = |z_i|²`, `Σ x_i = 1`:

- `c_i = 1 − x_i`, `|<ψ_i|ψ_j>|² = x_i x_j / ((1 − x_i)(1 − x_j))`
- the triple omitting `l` has `w = x_l` and `D = x_l / Π_{i≠l}(1 − x_i)`

**Full scan** (`n4.log`, step 1/48, 1,008 points up to symmetry, float).

| Bound | Maximum `r` | `v_crit` | Location `x` |
|---|---:|---:|---|
| Core-4 | 0.059073 | 0.82278 | `(0, 1/3, 1/3, 1/3)`: flagged trine |
| G1+ | 0.059073 | 0.82278 | flagged trine |
| Lin-13 | 0.061382 | 0.81585 | `(0, 0.292, 0.292, 0.417)` |
| Lin-7s | 0.080173 | 0.75948 | `(0, 1/6, 1/6, 2/3)` |

- The maximum of Core-4 sits on the face `x_l = 0`: a flag orthogonal to three coplanar rays. Its value is exact (Theorem A′).
- No analytic proof of the `n = 4` inequality was found. What exists: the exact extremal value, and a grid scan that says it is the maximum.

**Where the jump comes from.** Both extremals are a flag plus an equiangular qubit frame in the flag's complement, and both have `r = s/(2(1+s))`, `s = 1 − √(1 − t²)`, increasing in the pair overlap `t`. Three coplanar rays give at most the trine (`t² = 1/4`, 0.82278). A fourth ray allows the qubit SIC (`t² = 1/3`, 0.76742). Rays beyond five did not lower the value in any run.

## Cleanest target

**Core-4:** for every Parseval frame and every `Y`,

`Σ_T w_T min( F1_polar(T; Y), L_i, L_j, L_k ) ≤ (1/12) Σ_i c_i tr Y_i`,

`L_a = ½ tr(P_a^⊥ (Y_b + Y_c)) − ½ (λ_max − λ_min)(P_a^⊥ (Y_b − Y_c) P_a^⊥)`.

Reasons:

1. It is the smallest core that survives (Core-3 and Core-9 fail, no-`min` rules fail, the linearised version is unsettled).
2. Its worst frame and value are now exact: flagged tetrahedron, `(8 + 3√6)/20`, margin 0.0174 in `v` above 3/4.
3. The two regimes each use one ingredient. Hesse-like frames use only the polar term, and there F1 is exactly constant in `Y` (Theorem B). Flag-like frames use `L` with a `π/2` swap. A proof has to interpolate between a trace identity and a two-by-two eigenvalue bound.
4. The primal form of the target: on each triple, a mixture of the polar basis and of bases that contain one of the three rays, with Gurvits weights across triples, satisfies the lock at `τ = 1/12`.

Suggested first analytic step: the family "flag ⊕ qubit Parseval frame", where every weighted triple is `{a, b, flag}`, `L_flag` and `L_a` have the closed forms above, and the claim reduces to a statement about Bloch vectors with the qubit SIC as extremal.

## Not done

- Any proof of the Core-4 inequality beyond the three named frames; analytic proof at `n = 4`.
- Converged floors: CMA-ES budgets as stated; Core-4 at `n ≥ 10`; an exact-optimum check that the flagged tetrahedron is the global maximiser.
- Lin-13 at `n ≥ 10` or with larger budget at `n = 8`.
- Full atlas (966 of 9,660 frames).
- Closed-form saddle on atlas X01-01550.

## Files

- `verify_extremals.py`: exact certificate (Theorems A, A′, B)
- `core.py`: branches, cores, SOCP; `audit.py`, `audit.log`
- `joint2.py`, `joint_{Core-3,Core-4,Core-6,Core-9,Lin-7s,Lin-13}.log`, `.json`; `summ.py`; `screen1.log`, `screen2.log`
- `polish.py`, `polish_Lin-13_n9.log`, `.json`
- `smooth.py`, `smooth.log`; `n4.py`, `n4.log`; `atlas2.py`, `atlas2.log`, `atlas2.json`
- `pg.py`, `lock.py`, `kappa.py`, `game.py`, `atlas_frames.py`: copies from earlier folders
