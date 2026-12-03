# Fixed determinant partitions at 3/4: diagnostic, exact spectrum, verdict

**The universal equal-weight 3/4 theorem is not proved here.** No analytic, covering-free proof of the matrix-marginal system (1)-(3) was found, and the covering-free universal bound for the fixed law stays at `13√3/112`. This note records why the two proposed routes stall, with one exact result and one new numerical lead. Nothing in the archived folders was modified.

Status labels: **exact** means checked with rational arithmetic by `verify_partition_proof.pyz`; **float** means floating-point numerics only.

## Phase 1: one affine-scaling step does not clear every frame (float)

`phase1.py` runs one step from `Q = (1-η)·base + η I/3` under weights `∏ D_T^α` on the 58 two-step cases of `damped-scout.json.gz` and the 18 endpoints of `two-step-attacks.json.gz`. `ρ ≤ 1` means the step is positive.

| Base | α | η | Pass of 76 | Max ρ | Median ρ |
|---|---:|---:|---:|---:|---:|
| polar | 1 | 0.20 | 38 | 1.508 | 1.001 |
| polar | 1 | 0.25 | 46 | 1.160 | 0.937 |
| polar | 1 | 0.30 | 46 | 1.143 | 0.916 |
| polar | 1.5 | 0.30 | 46 | 1.095 | 0.957 |
| polar | 2 | 0.30 | 38 | 1.423 | 0.999 |
| polar | 3 | 0.30 | 27 | 2.187 | 1.058 |
| clock | 1 | 0.25 | 45 | 1.135 | 0.950 |
| clock | 1.5 | 0.20 | 43 | 1.645 | 0.991 |

All 40 settings are in `phase1_grid.json`. No setting reaches 76 of 76, and none is near `ρ ≤ 0.80`. Larger powers are worse for this test. On all 1,056 saved frames, clock base with `η = 0.25` passes 1,035 (max ρ 1.132) and polar with `η = 0.30` passes 925 (max ρ 1.114). The inverse-Gram base was not tested: it is not a three-outcome unit-trace measurement without a further normalisation, and no definition was given. The 200-step attack on max ρ was not run, since frames with ρ > 1 were already in hand for every setting.

Hesse itself has `ρ = 0.867` at `η = 1/5`, `α = 1`. The failing frames are near-coplanar, near-collision and near-reducible ones. So the statement "one step is positive on every frame" is false for every tested choice, and there is no uniform margin to prove even at the symmetric point.

## Phase 1, item 4: squared weights appear to bottom at Hesse (float)

`d2_floor.py` minimises the fixed-law visibility under `∏ D_T²` with CMA-ES: 8 runs of 2,500 evaluations, started from the lowest `α = 1` frame, a second low frame, Hesse and random frames.

| Start | Minimum under `α = 2` |
|---|---:|
| Hesse (two runs) | 0.793136, 0.793163 |
| Lowest `α = 1` frame (two runs) | 0.793183, 0.793197 |
| Low `α = 1` frame (two runs) | 0.793198, 0.793217 |
| Random (two runs) | 0.793312, 0.793767 |

Every run ended just above the Hesse value `(1 + 4cos(π/9))/6 ≈ 0.7931284`; none went below it. Under `α = 1` the archived floor is 0.789921, below Hesse. So, in this sample, the squared law never dips below Hesse. If `v_{D²}(E) ≥ v_Hesse` held for every frame it would give 3/4 with margin 0.043 and would make Hesse the worst equal-weight nine-ray frame for projective simulation. This is eight optimiser runs, not a bound. A uniform lower bound on `Z_2 = Σ_π ∏ D_T²` follows from the archived `Z ≥ 4096/729` by Cauchy–Schwarz over the 280 partitions: `Z_2 ≥ Z²/280`.

## Phase 2, Route A: the operator-norm estimate cannot be tightened into a proof

**Exact spectrum of `B_T`.** For `Q_i = a u_iu_i* + b(I − u_iu_i*)` with `a = 1 − 2η/3`, `b = η/3`, the form `Σ_i tr(H_i G_i H_i G_i)` is diagonal in the matrix units of the polar basis. On the 16-dimensional space of traceless Hermitian triples with zero sum its eigenvalues are

| Eigenvalue | Multiplicity | Sector |
|---|---:|---|
| `1/(ab)` | 6 | off-diagonal entry `(p,q)`, labels `p` against `q` |
| `(2/a² + 1/b²)/3` | 1 | diagonal, symmetric |
| `(1/a² + 2/b²)/3` | 2 | diagonal, two-dimensional |
| `(b + 2a)/(3ab²)` | 6 | off-diagonal entry `(p,q)`, third label against the other two |
| `1/b² = 9/η²` | 1 | diagonal, antisymmetric circulant |

Verified exactly for `η = 1/5, 3/20, 1/10, 1/4, 3/10`. At `η = 1/5` the spectrum is `[225/13, 225]`. The factor 225 in `Certificate.md` is therefore an attained eigenvalue, not slack: diagonalisation improves only the lower end (from 1 to 225/13).

**The Laplacian is not the weak link.** At Hesse the co-occurrence Laplacian is exactly `(3/4)I − J/12` (exact), with Fiedler value 3/4 and pinned inverse norm 12. On the hard frames the Fiedler value is 0.64 to 0.74 and the pinned inverse norm 12.0 to 12.3 (float).

**Why norms cannot close it.** The baseline marginal error is about 0.10 in coordinate norm on every frame tested, Hesse included (float). A norm chain gives `ρ ≤ (1/b)·‖B_T⁻¹‖·‖Y‖` with `‖Y‖ ≤ (9/η²)·‖L_pin⁻¹‖·‖Δ‖`; with the exact constants at `η = 1/5` this is of order `10²`, against a requirement of 1. The true ρ is 0.87 at Hesse and exceeds 1 on the hard frames. A bound that is two orders of magnitude loose cannot certify a quantity that is itself above the threshold on some frames.

## Phase 2, Route B: the dual quadratic model is the same step

`Φ_T(W)` is the maximum of `Σ_i tr(W_i X_i)` over unit-trace three-outcome measurements `X` on the triple, so any lower bound on `Φ_T` is a choice of blocks. With polar blocks alone the inequality `Σ_T m_T·polar(W) ≥ v Σ_i tr(W_iP_i)` for all traceless `W` holds only if `Σ_{T∋i} m_T Π_{iT} − vP_i` is a multiple of the identity for every `i`, which fails on generic frames. Adding the second-order rotation bonus gives the quadratic model whose stationarity equations are the affine-scaling step of Route A. Its validity is the positivity `ρ ≤ 1`, which Phase 1 shows fails on 21 to 131 of the saved frames depending on the setting. Route B has no extra room over Route A.

## The missing inequality

For the first-power law the open statement is the two-step test of `Damped.md`:

`ρ(Q) ≤ 1` or `ρ(Q + 3D/(4ρ(Q))) ≤ 1` on every frame.

Worst values seen: first-step ρ up to 1.16 at the best one-step settings; smallest accepted second-step eigenvalue 0.006080 (archived). The tightest covering-free universal bound for the law remains `13√3/112 ≈ 0.2010`, against a numerical floor 0.789921. The equal-weight record 29/40 is not improved.

A cleaner target came out of Phase 1: prove `v_{D²}(E) ≥ v_Hesse` for all frames, starting with whether Hesse is a strict local minimum of the squared law (the archived deformation argument shows it is not one for powers `α ≤ 1`).

## Replay

~~~sh
python3 -IS verify_partition_proof.pyz
~~~

It checks the `B_T` spectrum and the Hesse Laplacian exactly. `phase1.py`, `phase1_inspect.py`, `phase2.py` and `d2_floor.py` are the floating-point generators (NumPy, SciPy, CMA-ES, Clarabel); `d2_floor.log` and `d_floor_alpha2.json` hold the squared-weight runs with their frames.

---

# Follow-up: Hesse is a strict local minimum of the squared law (float)

`hesse_local.py` and `hesse_hessian.py` test the fixed-law visibility around Hesse. All values are floating-point SDP optima (Clarabel); nothing here is certified.

**Tangent space.** At Hesse the unit-norm and tightness constraints together with ray phases and common unitaries have rank 34 in the 54 real ray coordinates, leaving 20 physical directions.

**Second-order form.** With `q(G) = [(v(H+εG) + v(H−εG))/2 − v(H)]/ε²` at `ε = 0.03`, polarised over an orthonormal basis of the 20 directions, the eigenvalues are:

| Power α | Four-dimensional sector | Sixteen-dimensional sector | Hesse is |
|---|---:|---:|---|
| 1 | −0.039 | +0.043 | a saddle |
| 1.25 | +0.023 to +0.025 | +0.086 to +0.091 | a local minimum at this ε |
| 1.5 | +0.046 to +0.047 | +0.107 to +0.109 | a local minimum |
| 2 | +0.073 | +0.127 | a strict local minimum |
| 3 | +0.108 | +0.116 to +0.118 | a strict local minimum |

- For `α = 2` the direct quotient along the lowest eigenvector is 0.0734, 0.0732, 0.0727, 0.0711 at `ε = 0.01, 0.02, 0.05, 0.1`, so the quadratic behaviour is stable over a decade.
- For `α = 1` the quotient along the lowest eigenvector is −0.0409, −0.0399, −0.0375, −0.0335 at the same ε: Hesse is not a local minimum, in agreement with the archived deformation result.
- 160 random directions: under `α = 2` every one increases the value, with smallest quotient 0.018 at all four ε; under `α = 1` three or four of 160 decrease it.
- Phased SIC family `(0, 1, −e^{it})/√2`: under `α = 2` the value rises from 0.7931284 to 0.8008321 at `t = π/9`; under `α = 1` it falls to 0.7907065.

**Caveat for powers near 1.** The triples that open away from Hesse carry mass of order `ε^{2α}`. For `α` just above 1 this is not negligible against `ε²` at `ε = 0.03`, so the 1.25 row mixes orders and is not a clean second-order coefficient. The rows for `α ≥ 2` do not have this problem.

**What this gives.** Together with the eight global runs above, the squared law has Hesse as a strict local minimum and no lower value was found anywhere. The statement `v_{D²}(E) ≥ v_Hesse` for every equal-weight nine-ray frame is consistent with all the evidence and remains unproved. A proof would need (i) the local statement made exact, for which the 4 + 16 splitting of the second-order form suggests a Clifford-covariant calculation, and (ii) a global argument, for which nothing here supplies a mechanism.
