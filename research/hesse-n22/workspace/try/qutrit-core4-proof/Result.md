# Towards a proof of Core-4

**Unrestricted `v_3 ≥ 3/4` is not proved here.** One new theorem: the inequality holds at 1/12 on every four-ray Parseval frame, with an interval-arithmetic certificate that passes `python3 -IS`. Everything else is floating point (SOCP, CMA-ES): searches, not proofs. Nothing outside this folder was modified.

Status labels: **exact** (rigorous: outward-rounded intervals or ring identities, `python3 -IS` from an empty directory), **float**.

Short answers:

1. **Track 1 (float): no.** Every asymmetric geometry-only weight rule tested fails on the 195-frame pool, at every `n` from 4 to 9. Best 0.660.
2. **Track 2 (exact): yes, at 1/12.** For all `n = 4` Parseval frames, `Σ_T w_T min(L_i, L_j, L_k) ≤ (1/12) Σ c_i tr Y_i`. This is Core-3, so Core-4, Core-6 and G1+ follow. The sharp constant `(5 − 2√3)/26` is not proved.
3. **Track 3.** Ray splitting leaves `r` unchanged (proved, three lines). The flagged tetrahedron is a local maximum with flat directions, not a strict one (float). `n = 10, 12` do not beat it (float).

## Track 1: asymmetric ray-aware weights (float)

`Smooth(T; Y) = α_T F1 + Σ_a β_{T,a} L_a`, with `s_a` the polar leakage of ray `a` in the triple and `σ_a` its overlap sum.

Sanity check of rule (b) with `c_0 = 1`, `β_a = s_a/(1 + Σ s)`: it reproduces both exact extremals, flagged tetrahedron 0.077526 and flagged trine 0.059073, and passes Hesse (0.079877). It still fails elsewhere.

Worst `v_crit` per `n` on the pool (three named frames and 192 saved maximisers), best parameter of each family:

| Rule | Fails | `n = 4` | `n = 5` | `n = 6` | `n = 7` | `n = 8` | `n = 9` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Core-4 (with `min`), reference | 0 of 195 | 0.82278 | 0.76742 | 0.76745 | 0.76747 | 0.76748 | 0.76747 |
| (a) `β_a = γ s_a`, `γ = 0.75` | 77 | 0.65734 | 0.65742 | 0.65772 | 0.65773 | 0.65817 | 0.65850 |
| (b) `β_a = s_a/(c_0 + Σs)`, `c_0 = 1` | 77 | 0.66030 | 0.66041 | 0.66067 | 0.66066 | 0.66079 | 0.66117 |
| (b′) `β_a = s_a/(c_0 + kΣs)`, `c_0 = 0.1`, `k = 4` | 83 | 0.65964 | 0.65985 | 0.66007 | 0.66009 | 0.66046 | 0.66066 |
| (c) `β_a = γ σ_a`, `γ = 0.25` | 82 | 0.65574 | 0.65592 | 0.65636 | 0.65648 | 0.65682 | 0.65710 |
| (c′) `β_a = σ_a/(c_0 + Σσ)`, `c_0 = 3` | 77 | 0.65573 | 0.65591 | 0.65635 | 0.65648 | 0.65681 | 0.65716 |
| (d) saddle weights of the single-triple game (Gram only) | 107 | 0.62550 | 0.62655 | 0.62671 | 0.62669 | 0.62802 | 0.62874 |

- Grids: `γ, c_0 ∈ {0.25, 0.5, 0.75, 0.845, 1, 1.5, 2, 3}` for (a)–(c′); 20 pairs `(c_0, k)` for (b′). `γ = 0.845 = 1/(1+s)` is the tetrahedron's exact `q/s_a`.
- No rule passed the pool, so no joint adversary was run for them.
- (d) was tested in one form only: the dual weights of `max_Y min(F1, L_i, L_j, L_k)/μ_T` on the triple alone. Other Gram-only rules are not excluded.
- By minimax, per-triple weights without `min` always exist for each frame. They depend on the whole frame, not on the triple.

## Track 2: exact proof for all `n = 4` frames

~~~sh
python3 -IS verify_n4.py
~~~

SHA-256 begins `b451499f`. Runs about 5.5 minutes, 839 kB (certificate embedded). Passes from an empty directory. Three mutations (label swap in the library, `τ × 0.8`, weights `× 1.3`) are rejected.

**Theorem (exact).** For every Parseval frame of four rays in `C³` and all `Y_i ⪰ 0`, `Y_i P_i = 0`:

`Σ_T w_T min(L_i, L_j, L_k)(T; Y) ≤ (1/12) Σ_i c_i tr Y_i`.

Core-4, Core-6 and G1+ are pointwise below Core-3, so they satisfy the same bound.

**Proof structure.**

1. **Model (hand derivation, in the verifier's docstring).** The rows of a 4×3 isometry have Gram matrix `I − |z><z|`. Ray phases make `z ≥ 0`, relabelling makes `z_1 ≤ z_2 ≤ z_3 ≤ z_4`. Then `√c_i ψ_i = e_i − z_i z` in `z^⊥ ⊂ R⁴`, `c_i = 1 − z_i²`, and the triple omitting ray `l` has weight `z_l²`. The frame is real.
2. **Library.** On each triple, 15 explicit bases, each containing one of the triple's rays (so each is an instance of some `L_a`), plus three "crude" entries (a ray and any completion, leakage bounded by 1):
   - `n_ab = (z_l e_c − z_c e_l)/√(z_l² + z_c²)`, the normal to `ψ_a, ψ_b`;
   - `e_{b|a} = ((z_c²+z_l²) e_b − z_b(z_c e_c + z_l e_l))/√((z_c²+z_l²)(1−z_a²))`, the direction of `P_a^⊥ ψ_b`;
   - Gram–Schmidt `(ψ_a, e_{b|a}, n_ab)` with both label assignments (12 bases);
   - `ψ_a` with the symmetric pair about the bisectors of `e_{b|a}`, `e_{c|a}` (3 bases).
3. **Certificate.** An octree on `[0, 3/4]³` in `(z_1, z_2, z_3)`: 11,721 splits, 12,831 leaves certified outside the sorted domain, 69,217 leaves each with constant mixture weights for which the lock `K_i N_i K_i ⪯ τ c_i K_i` is certified on the whole leaf.
4. **Lock test.** `(τ − crude) I − Σ f v vᵀ ≻ 0` as a 4×4 interval matrix (`v` the projection of the basis vector onto `ψ_i^⊥`), entries enclosed in mean-value form with interval automatic differentiation, positivity by interval Gaussian elimination. Floats are used only as outward-rounded interval endpoints.

**Why 1/12 and not the sharp value.** The library's best lock value peaks near 0.0624 on a coarse scan (`n4num.log`); Core-4's true maximum is `(5 − 2√3)/26 = 0.05907` at the flagged trine (previous folder). A certificate at 0.07 was not attempted.

**Algebraic reason it works at `n = 4` (float observation, not part of the proof).**

- No polar basis is needed: bases through a frame ray suffice. Core-3 already passes at `n = 4` (0.0609) and `n = 5` (0.0801).
- At `n = 4` weight and determinant are tied: `w_l = x_l`, `D_l = x_l / Π_{i≠l}(1 − x_i) ≥ 27 x_l/(2 + x_l)³`. A triple with real weight has large `D` (0.59 at the uniform point, 0.75 at the trine), and such triples nearly pass alone.

**Does it generalise to `n = 5`?** Not as it stands. The `n = 4` proof is Core-3, and Core-3 fails from `n = 6` (0.730) and on Hesse (0.681). From `n = 6` frames can carry all their weight on triples with `D = 3/8`, where the polar term is indispensable. The tie between weight and determinant is special to `n = 4`.

## Track 3: collapse to the flagged tetrahedron

**Ray splitting (proved).** Replace `c_0 P_0` by two copies with weights `s c_0` and `(1−s) c_0`.

- Triples containing both copies have `D_T = 0`. For other triples the weight is linear in the copy's share.
- `≥`: put the same `Y_0` on both copies; the value is unchanged.
- `≤`: Core-4 is concave in `Y` (minimum of concave functions), so `s·UB(…, Y′) + (1−s)·UB(…, Y″) ≤ UB(…, sY′ + (1−s)Y″)`, and the normalisation `Σ c_i tr Y_i` is preserved.

So `r` is exactly invariant, for any bound that is concave in `Y`. Float check (`stab.log`): tetrahedron ray split with shares 0.5, 0.3, 0.05 and flag split give 0.0775255 each time; Hesse with one ray split gives 0.068957195.

Consequence: `sup_frames r` is non-decreasing in `n`, and every frame has higher-`n` copies with the same `r`. The searches at `n = 6..9` end on such copies of the tetrahedron.

**Local stability (float).** `G = G_0 + ε Δ`, `‖Δ‖ = 1`, `G_0` the tetrahedron with a tetrahedron ray split, the flag split, or a sixth ray of weight 0.

| Start | `ε` | 40 random directions: max, median of `r − r_0` | CMA-ES maximum of `r − r_0` |
|---|---:|---|---:|
| split tetrahedron ray | 0.10 | −5.3e-4, −1.1e-3 | −6.4e-5 |
| | 0.03 | −1.4e-4, −3.0e-4 | −2.3e-5 |
| | 0.01 | −4.5e-5, −9.4e-5 | −4.1e-6 |
| split flag | 0.10 | −3.5e-4, −1.1e-3 | −4.6e-5 |
| | 0.01 | −8.8e-6, −8.7e-5 | −1.5e-6 |
| sixth ray, weight 0 | 0.10 | −3.8e-4, −1.1e-3 | −7.6e-5 |
| | 0.01 | −9.0e-6, −8.7e-5 | −1.9e-6 |

- No direction increases `r`.
- Generic directions lose at first order: median `r − r_0 ≈ −0.009 ε` at all three scales. `r` has a kink at the tetrahedron (10 tied branches per triple), so there is no second derivative to speak of.
- The best directions approach 0 from below: flat directions exist (the splitting family). The tetrahedron is a local maximum, **not strict** inside `n ≥ 6`.

**`n = 10` and `n = 12` (float, 8 seeds each, 3,000 evaluations).**

| `n` | Largest `r` | `v_crit` | Other seeds |
|---:|---:|---:|---|
| 10 | 0.077461 | 0.76762 | 0.76812, 0.76823, 0.77364, 0.78253 to 0.78305 |
| 12 | 0.077463 | 0.76761 | 0.76825, 0.76870, 0.77370, 0.78153 to 0.78234 |

Nothing exceeds `(4 − √6)/20 = 0.077526`. Random seeds stop near 0.7825 at this budget, so these are not converged floors.

**Sharpest path from `n = 4` to all `n` (opinion).**

1. Splitting invariance says the problem lives on measures over rays, not on a fixed `n`. No reduction of `n` is available from it: `r` is cubic in the measure, so no Carathéodory argument applies directly.
2. The `n = 4` method (explicit bases through a ray, interval certificate over the moduli) scales badly: `n = 5` has 8 real moduli after gauge and needs the polar basis for safety at higher `n`.
3. What the evidence supports as a proof shape: two regimes. Triples with large `D_T` handled by `L` (as at `n = 4`), triples with small `D_T` handled by the polar term (as on Hesse, where F1 is exactly constant in `Y`), and a weight argument (Cauchy–Binet) to interpolate. That interpolation is the missing lemma; Track 1 shows it cannot be a per-triple weight rule depending only on the triple.

## Not done

- Core-4 for any `n ≥ 5`.
- The sharp `n = 4` constant `(5 − 2√3)/26`; a certificate for Core-4 itself (rather than Core-3) at a smaller constant.
- Machine-checked form of the `n = 4` model lemma (step 1 is a hand derivation).
- General Gram-only weights for Track 1 beyond the single-triple saddle.
- Converged adversary at `n = 10, 12`.

## Files

- `verify_n4.py`: exact certificate; `n4lib.py`: model, library, interval lock test; `gen_n4.py`, `gen_n4.log`, `n4_cert.json`, `verify_n4_head.txt`, `verify_n4_tail.txt`: certificate search and assembly
- `n4num.py`, `n4num.log`, `n4_lib.log`: float cross-checks of the library against the SOCP
- `core.py` (asymmetric rules added), `joint2.py`, `screenA.log`, `screenA2.log`, `pern.py`, `pern.log`, `named_check.py`, `named_check.log`
- `stab.py`, `stab.log`; `joint_Core-4_n10_12.log`, `joint_Core-4.json`
- `pg.py`, `n4.py`, `polish.py`, `summ.py`, `lock.py`, `kappa.py`, `game.py`, `atlas_frames.py`: copies from earlier folders
