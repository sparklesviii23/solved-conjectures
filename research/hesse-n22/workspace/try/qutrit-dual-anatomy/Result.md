# Dual anatomy at k = 7, averaging over triples, and the exact pair-plus-one threshold

**Statement 2 (`k = 7`, `κ* ≤ 2` ⇒ `v ≥ 3/4`) is not proved here.** One explicit weighted average over triples survived every attack run against it, with a relative margin of about 1.8%. That is a candidate inequality backed by floating-point search, not a theorem. Separately, the pair-plus-one threshold `t_0` now has a closed form with an exact lower-bound certificate.

Status labels: **exact** (`python3 -IS`, standard library, rational/algebraic arithmetic), **float** (Clarabel/SCS, CMA-ES). Only Part 3 has an exact component. Nothing outside this folder was modified.

Short answers:

1. Worst-case `Y_i` are all nonzero, and off Hesse they are strongly biased (`β` 0.14 to 0.73) toward a same-cluster neighbour. On Hesse they are isotropic and uniform.
2. Yes, one average survives: weight `w(T) = w_i w_j w_k D_T` with the closed-form bound G1+ (defined below). Every other candidate tested is broken.
3. `t_0` is the root near 0.6063 of `22064113x⁴ − 3647700x³ − 5597642x² + 640332x − 499103`; the optimal tilt satisfies `sin²α = τ`.

Notation: `τ = (1 − v)/3 = 1/12`; `μ_i = tr Y_i`, `Σ μ_i = 1`; `μ_T = Σ_{a∈T} μ_a`; `w_i` = `κ*`-optimal weights normalised to sum 1; `D_T = |det[ψ_i ψ_j ψ_k]|²`.

## Part 1: the worst-case adversary (float)

`anatomy.py`: column generation to gap below 1e-10 (Clarabel, tight tolerances), final master re-solved with SCS (values agree to 1e-8; `Y` entries to 2e-4, so `Y` is determined less sharply than the value). 13 sets: one Hesse seven-subset, the four `lib56` failing sets, eight kill-test minimisers at `κ* ≤ 2.0`. Raw `Y` in `anatomy.json`.

| | Hesse 7-subset | 12 other hard sets |
|---|---|---|
| Game value at 3/4 | +0.00616 | +0.00570 to +0.00952 |
| Nonzero `Y_i` | 7 of 7 | 7 of 7 |
| `μ_i` | 0.143 to 0.144 | 0.032 to 0.255 |
| Bias ratio `β_i` | 0.001 | 0.14 to 0.73; one ray rank-1 (`β = 1`) |
| Isotropic-only adversary | +0.00616 (bias gains 1e-7) | +0.00924 to +0.01337 (bias gains 0.0034 to 0.0048) |

- **Support.** Every ray is active, including rays with `κ*` weight 0. Those carry `μ` 0.09 to 0.25, among the largest.
- **`μ` against `κ*` weights.** Anti-correlated: correlation −0.40 to −0.98 on ten of the twelve non-Hesse sets (−0.02 and −0.62 to −0.71 on the rest). The adversary loads the rays that the frame weights neglect.
- **Rank.** Mixed. Neither isotropic nor rank-1 except at the extremes above.
- **Direction.** On rays with positive `κ*` weight in the clustered sets, the top eigenvector of `Y_i` is the projection of a same-cluster neighbour: alignment 0.95 to 1.00. It also matches the best-aligned polar error direction (0.93 to 1.00). On the two random minimisers alignment is 0.80 to 0.99.
- **Isotropic check.** Restricting to `Y_i = (μ_i/2) K_i` raises the game value by 50% to 65% off Hesse. Bias is essential to the adversary there; on Hesse it is irrelevant.

## Part 2: closed-form bounds and averaging (float)

### Closed-form upper bounds `UB(T, Y)` on `min_U Σ_a <u_a|Y_a|u_a>`

All start from `U_0 = polar(X_T)`; `L(U) = Σ_a <u_a|Y_a|u_a>`.

- **G1** (single-plane Givens optimum): `min_{a<b} [ L(U_0) − <u_a|Y_a|u_a> − <u_b|Y_b|u_b> + tr(W*Y_bW) + λ_min(W*(Y_a − Y_b)W) ]`, `W = [u_a u_b]`. The 2×2 eigenvalue is a square root.
- **DESC** (trace-polynomial descent): `L(U_0) − ‖Ω‖_F² / (2M)`, `Ω = U_0*G − G*U_0`, `G = [Y_a u_a]`, `M = (1 + √2)·max_a λ_max(Y_a)`. `M` bounds the second derivative along the geodesic (derivation: `Ω` is traceless skew-Hermitian, so `‖Ω‖_op² ≤ (2/3)‖Ω‖_F²`; shift each `Y_a` by half its top eigenvalue). Not checked beyond numerical consistency.
- **CAY** (Cayley–Newton step): `L(U_0·Cay(−tΩ))`, `t = ‖Ω‖_F² / L''(0)`, `L''(0) = Σ_a ([Ω,[Ω,Z_a]])_{aa}`, `Z_a = U_0*Y_aU_0`. Rational in the entries.
- **G1+**: G1 applied from four fixed starts of the triple, the polar basis and the three anchored bases (`u = ψ_i` exactly, Löwdin pair of the other two rays projected to `ψ_i^⊥`), taking the minimum. 12 square-root expressions per triple.

Best triple against the adversary on `Y`, value `min_Y max_T [τμ_T − UB]` on the 13 sets (`ub_adv.py`):

| Bound | Lowest payoff over the 13 sets | Method | Verdict |
|---|---:|---|---|
| exact per-triple optimum (reference) | +0.00570 | column generation | |
| CAY | +0.00565 | CMA-ES, 3,000 evaluations × 3 starts | keeps the margin |
| G1 | +0.00343 | exact (the adversary's problem is convex) | keeps a margin, about half |
| DESC | **−0.00047** | CMA-ES | broken on two sets |

G1 and G1+ are minima of functions concave in `Y`. So for fixed rays the adversary's problem against them is an SOCP and is solved exactly; that is the reason to prefer them over CAY.

### Averages `Σ_T w(T)(UB(T, Y) − τμ_T) ≤ 0`

`A` = maximum over `Y` of the left side with `w` normalised to sum 1. For geometry-only `w` and UB ∈ {polar, G1, G1+, exact optimum} the maximum is a concave program, solved exactly (`avg.py`, `gate.py`, `gplus.py`). For `Y`-dependent `w` it is a CMA-ES search (`yw.py`).

**Fixed hard sets (13).**

| Weight `w(T)` | polar | G1 | exact per-triple optimum |
|---|---|---|---|
| `1` | fails | fails | **fails** (12 of 13 sets, up to +0.017) |
| `w_i w_j w_k` | fails | fails on 4 | fails on 2 sets (up to +0.0096) |
| `D_T` | fails off Hesse | fails on 10 | fails on one set (+0.0015) |
| `D_T²` | fails off Hesse | passes, margin 0.0005 to 0.0056 | passes |
| `D_T [D_T ≥ 0.3]` | fails off Hesse | fails on one set | passes |
| `w_i w_j w_k D_T`, `…D_T²`, `…D_T³` | fails off Hesse (up to +0.014) | passes | passes |
| `μ_i μ_j μ_k`, `μ_i μ_j μ_k D_T`, `μ_i μ_j μ_k D_T²` | | broken | **broken** on 12 to 13 sets (up to +0.13) |
| `(μ_i+μ_j+μ_k) w_i w_j w_k D_T`, `…D_T²` | | broken on 7 to 8 sets (up to +0.0019) | not broken, margin 0.0001 to 0.006 |

- The polar bound alone passes only on Hesse. A Y-adapted step is required.
- `μ_i μ_j μ_k`-type weights fail for a structural reason: `Y` supported on one near-coplanar triple leaves only that triple weighted. They also say nothing when `Y` sits on two rays.

**Joint adversary over `(Q_7, Y)`, `κ*(Q_7) ≤ 2`** (CMA-ES over the rays, exact inner maximum over `Y`).

| Weight | Bound | Result |
|---|---|---|
| `D_T²` | G1 | **broken** on all 16 seeds, +0.0014 to +0.0123 |
| `D_T²` | exact per-triple optimum | **broken**: +0.0033 at a set with `κ* = 1.9788`, unrestricted lock 0.81686 |
| `w_i w_j w_k D_T` | G1 | **broken** on 3 of 16 seeds, +0.0016 to +0.0022 |
| `w_i w_j w_k D_T` | exact optimum, at those three breakers | −0.0053 to −0.0055: the weight survives, G1 was too weak |
| `w_i w_j w_k D_T` | **G1+** | **not broken** (below) |

### The survivor

**Candidate inequality.** For every seven-ray set with `κ* ≤ 2` and every admissible `Y`:

`Σ_T w_i w_j w_k D_T · ( G1+(T, Y) − (1/12) μ_T ) ≤ 0`.

Rays of `κ*` weight 0 drop out of the sum, so the meaningful quantity is the scale-free margin

`ρ = max_Y [ Σ_T w(T)·G1+(T, Y) / Σ_T w(T)·μ_T/12 ] − 1`, pass iff `ρ ≤ 0`.

(The plain maximum with `Σ μ = 1` tends to `0⁻` when one weight shrinks to zero; `ρ` removes that plateau.)

| Test | Result |
|---|---|
| 13 hard sets | `ρ` about −0.15 (Hesse −0.157); absolute margin −0.0041 to −0.0074 |
| Joint adversary, `k = 7`, 20 seeds × 2,500 evaluations | worst `ρ = −0.0187`; 13 seeds end between −0.019 and −0.026 |
| Polish from the six worst, 12 runs × 3,000 | worst `ρ = −0.0179`; all 12 between −0.0190 and −0.0179 |
| `k = 5`, 12 seeds × 6,000 | worst `ρ = −0.0177`; three random seeds reach −0.018 to −0.020 on their own |
| `k = 6`, 12 seeds × 4,000 | worst `ρ = −0.0178` |
| `k = 4`, 12 seeds × 4,000 | worst `ρ = −0.0323`, all 12 between −0.0328 and −0.0323 |
| Atlas, every 20th frame: 483 frames, 8,003 seven-subsets with inherited condition number ≤ 2 | 0 failures, worst `ρ = −0.131`, median −0.229 |

- **Extremal structure.** All worst cases have `κ* = 2.000` and exactly five rays of positive weight, weights about (0.303, 0.187, 0.186, 0.164, 0.160). The unrestricted lock there is 0.82 to 0.90, far from 3/4: the 1.8% is the slack of this particular average, not of Statement 2.
- **Model check.** At the SOCP optimum the bound was rebuilt from explicitly rotated orthonormal bases: agreement to 2e-7 (`gplus_verify.py`).

**What stands between this and a proof.**

- The margin is 1.8% and the search kept creeping (−0.0193 to −0.0177 across passes). A converged floor is not established. A break is possible.
- `w_i` are `κ*`-optimal weights: the output of an SDP, not unique, not a closed formula. Inherited tight-frame weights were not tested as a replacement.
- The atlas check covers 483 of 9,660 frames, not all. The full scan costs about 6 core-hours and was not run.
- `w_i w_j w_k D_T²` and `…D_T³` passed the fixed sets with G1 but were not put through the joint adversary.
- If it holds, the proof obligation is: a sum of at most 35 × 12 terms, each linear in `Y` minus a Euclidean norm of a linear map of `Y`, is non-positive on the cone. That is a finite-dimensional conic inequality in `(Q_7, Y)` with no known analytic handle yet.

## Part 3: pair-plus-one

Rays `ψ_{1,2} = (c, ±d, 0)`, `ψ_3 = e_3`, `c² = (1+t)/2`, `d² = (1−t)/2`, `s = √(1−t²)`.

### Optimal mixture (read off the saddle, `ppo_explore.py`)

- **Family A**, weight `1 − π`: `u_3 = (0, sin α, e^{iφ} cos α)`, `u_{1,2} = (1, ±cos α, ∓e^{iφ} sin α)/√2`, labels (1, 2, 3), phase `φ` averaged. This is the polar basis rotated by `α` about the bisector.
- **Family B**, weight `π`: `(1, ±1, 0)/√2` labelled 1 and 2, `e_3` labelled 1 or 2 with equal weight. A repeated-label basis.

Constraints:

- label 3: leakage `sin²α |e_2><e_2|` ⇒ **`sin²α = τ`** (tilt law);
- label 1, `e_3` direction ⇒ **`π = τ/(1 − 2τ)`**;
- label 1, in-plane direction ⇒ `(1 − 3τ)[1 − τ(1+t)/2 − s√(1−τ)] + τ(1 − s) = τ(2 − 3τ)`.

The last equation gives `v(t) = 1 − 3τ(t)`. It matches the lock SDP to 8e-9 at eleven values of `t` from 0.1 to 0.9 (**float**, `ppo.py`).

### `t_0` (value 3/4, `τ = 1/12`, `α = arcsin(1/√12) = 0.29284` rad, `π = 1/10`)

- `63 − 3t_0 = (8 + 12√33)·√(1 − t_0²)`.
- `t_0 = 0.60630332290718204655958214557165368917346851545178…`
- Minimal polynomial of `t_0`: `22064113x⁴ − 3647700x³ − 5597642x² + 640332x − 499103`.
- `D_0 = 1 − t_0² = 0.63239628063170933820135408281600569067848376530011…`, minimal polynomial `486825082476769D⁴ − 1686980603373984D³ + 2153971859313024D² − 1199479813171200D + 245912578560000` (sympy; not part of the exact script).

### Certificate

~~~sh
python3 -IS verify_ppo.py
~~~

SHA-256 begins `d9eadab8`. Passes from an empty directory. Exact arithmetic in `Q(√3, √11)`.

| Claim | Status |
|---|---|
| The mixture above is lock-feasible at 3/4 for a rational point with `t_0 − t < 1e-10`; so the lock value is ≥ 3/4 there | **exact** |
| Feasibility of the mixture ⇔ `63 − 3t ≤ (8 + 12√33)s`, at 11 rational points | **exact** (pointwise, not symbolic in `t`) |
| `[9(21−x)² − 4816(1−x²)]² − 192²·33·(1−x²)²` equals the quartic; it changes sign on `[0.60630332290718204, 0.60630332290718205]` | **exact** |
| The lock value is below 3/4 for `t > t_0` (the mixture is optimal) | **float only**: dual game gap 1e-10, SDP agreement 2e-9 |

So `t_0` is certified as a lower bound for the true crossing and matches it to nine digits. An exact dual certificate was not built.

### Does the tilt law explain Rule A / J1? No.

At the pair-plus-one saddle `Y` the polar basis is a symmetric critical point of `L`: the gradient vanishes, and the optimum sits at `±α` on either side. Rule A, J1, G1, CAY, DESC and Jacobi started from the polar basis all return the polar basis, payoff −0.000307 against 0 for the tilted basis (`ppo_rules.py`). Only random restarts find the tilt. The rules also never produce Family B. This set has `κ* = (1+t_0)/(1−t_0) ≈ 4.08`, outside the `κ* ≤ 2` class, so it does not contradict the earlier finding that A and J1 were unbeaten there. It does show that polar-started first-order rules have a blind spot at symmetric saddles.

## Not done

- Exact dual certificate at `t_0`.
- Converged floor, or any proof, for the surviving average.
- Full 9,660-frame atlas scan; inherited weights in place of `κ*` weights.
- Joint adversary for CAY (not concave in `Y`) and for the `(μ_i+μ_j+μ_k)`-weighted variants.

## Files

- Part 1: `anatomy.py`, `anatomy.log`, `anatomy.json`
- Part 2: `avg.py`, `avg_geo.py`, `avg_geo.log/.json`; `ub_adv.py`, `ub_adv.log/.json`; `yw.py`, `yw.log/.json`; `gate.py`, `gate_joint_www_D.log/.json`, `gate_joint_D2.log/.json`, `gate_check.py`; `gplus.py`, `gplus_joint_www_D.log/.json` (plain margin), `gplus_joint_rel_www_D.log`, `gplus_joint_www_D_rel.json`; `gplus_polish.py/.log/.json`; `gplus_small.py`, `gplus_small_k{4,5,6}.log/.json`; `gplus_atlas.py`, `gplus_atlas_rel_www_D.log`, `gplus_atlas_abs_www_D.log`; `gplus_verify.py`; `atlas_frames.py`
- Part 3: `ppo_explore.py`, `ppo.py`, `ppo_rules.py`, `verify_ppo.py`
- Copies from earlier folders: `lock.py`, `kappa.py`, `game.py`, `pullback.py`, `lib56.py` (import-time argument parsing removed in this copy)
