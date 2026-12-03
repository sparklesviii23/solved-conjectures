# Reducible-limit model for the 84-clock question

**Status: numerical evidence only. The universal 3/4 claim is not proven and no counterexample was found.** Nothing here is a certificate. All numbers are floating-point LP optima from SciPy HiGHS, minimised with Nelder–Mead or CMA-ES.

## Setting

A reducible equal-weight nine-ray Parseval frame is three copies of an axis `e3` plus six rays in the orthogonal plane whose Bloch vectors sum to zero. Plane rays may coincide; the possible multiplicity patterns are `1^6`, `2,1^4`, `2,2,1,1` and `2,2,2` (doubled trine).

## Findings

1. **Qubit collapse.** On a reducible frame with bases of the form `{e3, b, b⊥}`, the qutrit visibility `v` corresponds to a qubit visibility `v' = 3v/(v+2)` for the six-outcome plane measurement. `v = 3/4` corresponds to `v' = 9/11`.

2. **Independent triples alone fail.** Using only the triples that are independent at the reducible frame (one axis ray, two distinct plane rays), the visibility minimised over plane configurations is 0.69614, matching `v' = √(3/5)`. Every Nelder–Mead start in `red.py` reached this value. So any proof of the 3/4 claim must use the bases of triples that are dependent at the limit; the full-spark reduction in `../theory/Global-reduction.md` has no uniform margin there.

3. **Resonance law.** For a triple that is dependent at the limit, with dependency `Σ n_k ψ_k = 0` and contrast coefficients `λ = (1, ω², ω)`, the Schur complement of the contrast on the collapsing direction is `|a·n|² / (n† Λ̄ n)`, where `a` holds the first-order out-of-plane components. Its phase is `arg(Σ λ_k |n_k|²)`, independent of the splitting. `chk.py` checks this on 9 random cases at `ε = 1e-4`.
   - Generic dependent triple: the limit basis is the collapsing direction plus the 2×2 clock eigenbasis.
   - Coincident rays `p = p'` in `(p, p', q)`: the phase always equals the eigenphase of the negative eigenvector `u₋` of `P_q − P_p`. The positive eigenvector `u₊` stays in the basis; `u₋` mixes with the collapsing direction `k` by an angle and phase fixed by higher-order splitting data. The same holds for two axis rays plus one plane ray, with `u₊ = ψ_p`, `u₋ = e3`, `k = ψ_p⊥`.

4. **Idealised adversary.** Give the adversary independent control of the mixing angle and phase of every resonant basis, an arbitrary plane basis for `(p, p', axis)`, an arbitrary basis for the three-axis triple, and the frame parameters. Minimum found per stratum (CMA-ES, 11 seeds, 7000 evaluations each):

   | Plane multiplicities | With generic plane-triple bases | Without them |
   |---|---:|---:|
   | 2,2,1,1 | 0.76993 | 0.76993 |
   | 2,1,1,1,1 | 0.77009 | 0.77001 |
   | 1,1,1,1,1,1 | 0.77011 | 0.77020 |
   | 2,2,2 | 0.82278 | not run |

   Rows two and three are unconverged searches drifting toward the 2,2,1,1 configuration, which is why "without" is not always below "with". The 2,2,1,1 minimiser has heights `c ≈ 0.30` and azimuth `φ = π/2` in the structured-panel parametrisation of `../search/Adversarial-84.md`. The certified upper bound 0.772268 and the floating-point 0.7715 from that search sit just above this value.

## Limits of this evidence

- The model describes the limit at the reducible locus. It gives no radius and no statement at finite distance.
- The mixing form in item 3 for coincident rays comes from a leading-order argument; the effective 2×2 unitary on `span(u₋, k)` was not derived in closed form.
- The adversary's choices are treated as independent, so the model can only underestimate the true local infimum, if the mixing form is right.
- Non-reducible degenerate strata and the rest of the frame space are not covered.

## Files

| File | Purpose |
|---|---|
| `core.py` | Clock bases and the visibility LP |
| `t1.py` | Hesse check against `(1+4cos(π/9))/6` |
| `red.py` | Independent-triples-only minimum on reducible frames |
| `ideal.py` | Fixed bases on the 2,2,1,1 family, `(c, φ)` grid |
| `ideal2.py` | Idealised adversary on 2,2,1,1 |
| `ideal3.py` | Idealised adversary on any stratum with two singleton points; third argument `noclean` drops plane-triple bases |
| `chk.py` | Resonance-law check and the 2,2,2 stratum |
| `*.npy` | Best parameter vectors from the recorded runs |

Run from this directory, for example:

~~~sh
uv run --no-project --with numpy --with scipy --with cma python3 ideal3.py 7000 2211
~~~

---

# Second pass: coarse measurements, a lower stratum, and a new record frame

**Status unchanged: the universal 3/4 claim is not proven and no counterexample was found.** Everything below is floating-point.

## Contrast factorisation and the phase law

For a triple with ray matrix `X = [x_1 x_2 x_3]` the contrast is exactly `C = X Λ X†`, `Λ = diag(1, ω², ω)`. If `X` has singular triples `(σ_i, a_i, b_i)` with `σ_3` small, then `C⁻¹ = X⁻† Λ̄ X⁻¹ = σ_3⁻² (b_3† Λ̄ b_3) a_3 a_3† + O(1/(σ_2 σ_3))`. So whenever `|b_3† Λ̄ b_3| ≫ σ_3/σ_2`, `a_3` is an approximate eigenvector of the polar factor with eigenphase `arg(Σ_k λ_k |n_k|²)`, `n = b_3`. This is the resonance law of the first pass, now for any near-dependent triple and with an error scale. It fails only for rank-one limits and for balanced dependencies `|n_1| = |n_2| = |n_3|`.

## Coarse-graining principle

Merging outcomes of a clock measurement is a relabelling, so any simulator built from coarsened clock measurements is a valid clock simulator. For a resonant triple, merge the two columns the splitting controls into one rank-two outcome: the measurement `{u₊, I − u₊}` does not depend on the splitting. Define `w_τ(F)` as the visibility LP in which every clock measurement is coarsened over eigenphase clusters with chord gap below `τ` (triples with two tiny contrast singular values are dropped). Then `w_τ(F) ≤ v(F)` for every `τ` and every full-spark `F`. `coarse.py` has the LP for measurements of any rank; `wtau.py` has `w_τ`.

- Reducible locus, exact coarse library (`obl.py`): minimum 0.769933 on strata 2,2,1,1 / 2,1,1,1,1 / 1^6, with and without plane-triple bases. Same value as the idealised adversary of the first pass.
- Minimiser (`min2211.py`): `c = 0.298369`, `φ = π/2`. Only the six pair bases and the two coarse measurements `{ψ_C, I − ψ_C}`, `{ψ_D, I − ψ_D}` of the singleton plane rays are needed.
- On the five leader frames of `../search`, `w_0.2` is within 0.002 of the fine value.

## A lower, non-reducible stratum

Global CMA-ES on `w_0.2` over all nine-ray frames (`gsearch.py`, 54 real parameters, retraction to the frame manifold) converged from random, near-reducible, cluster and prior-leader starts to one stratum: **two coincident ray pairs, otherwise irreducible** (multiplicities 2,2,1,1,1,1,1). The 14 triples containing a coincident pair are the coarsened ones.

| Quantity | Value |
|---|---:|
| `w_0.2` minimum, first batch (11 starts, 7000 evaluations) | 0.760980 |
| `w_0.2` after polish (11 runs from that frame) | 0.760531 to 0.760574 |
| `w_0.2`, 11 cluster starts | ten runs 0.760646 to 0.767125, one run 0.726947 (see below) |
| Fine visibility, splitting optimised (`split_adv.py`) | 0.765102 |
| Fine visibility, joint optimisation (`split_adv2.py`, `record_frame.npy`) | 0.764556 |

`record_frame.npy` has frame-operator residual 3.6e-12 and smallest contrast singular value 2.9e-7. It is below the previous floating-point low 0.771501 and the certified 0.772268. It is not certified.

So near this stratum the infimum of the fine visibility lies in [0.76053, 0.764556] in floating point, about 0.01 above 3/4.

## The 0.726947 run

One cluster start ended at `w_0.2 = 0.726947` (`weak_tau02_frame.npy`). That frame is at finite distance from the reducible 2,2,1,1 locus (cluster overlaps 0.997 to 0.998). Its fine visibility is 0.781180, `w_0.05 = 0.780922`, `w_0.1 = 0.775120`. Threshold 0.2 merges 30 measurements whose gaps are 0.02 to 0.2 and are not degenerate. A CMA-ES search of `w_0.02` from that frame (11 runs, 6000 evaluations) bottomed at 0.771581. So this is a weak bound, not a low-visibility frame. It also shows that no single threshold gives a bound above 3/4 everywhere: a proof by this route needs a threshold that shrinks away from the strata.

## What a proof by this route still needs

1. An explicit modulus of continuity for cluster spectral projectors in terms of `X`, the gap and `|n†Λ̄n|`.
2. A threshold rule `τ(F)` and a certified covering of the frame space on which `w_{τ(F)} > 3/4`. The space is 20-dimensional and the margin is about 0.01; no covering was attempted.
3. Treatment of rank-one limits and balanced dependencies, where the phase law gives nothing.

## Added files

| File | Purpose |
|---|---|
| `coarse.py` | Visibility LP for measurements with elements of any rank |
| `obl.py` | Coarse library on reducible strata |
| `min2211.py` | 2,2,1,1 minimiser and the measurements it needs |
| `wtau.py` | `w_τ`, retraction, check on prior leader frames |
| `gsearch.py` | Global CMA-ES on `w_τ`; args: evaluations, τ, seed offset, start kind, sigma, start file |
| `inspect_best.py` | Overlaps, gaps and `w_τ` ladder of a saved frame |
| `split_adv.py`, `split_adv2.py` | Minimise fine visibility over pair splittings |
| `gsearch_batch2.log`, `gsearch_batch3.log` | Recorded search outputs (the `kind` column in these logs is `seed mod 4`, not the start kind used) |
| `gsearch_best_*.npy`, `record_frame.npy`, `split_adv_best.npy`, `weak_tau02_frame.npy` | Saved frames |

---

# Certified enclosure of the two-pair record frame

The record frame is now enclosed with the archive's own exact tooling (`../search/generate_sub_hesse.py`, `../search/verify_sub_hesse.py`, `../cert/generate_primal.py`, `../cert/verify_primal.py`). Both certificates use the same exact Parseval centre: the same nominal rational rays (denominator `10^28`) and the same verified contraction, centre radius `1e-25`.

| Bound | Value | Certificate |
|---|---:|---|
| Upper, all 84 clocks, every labelling | 764556/1000000 | `record-dual.json.gz`: separation at `v = 153/200` with rational margin above `1/10000` |
| Lower, clock-only simulator | 152891/200000 = 0.764455 | `record-primal.json.gz`: 42 retained bases, generator cutoff `3e-6` |

So this exact frame has 84-clock visibility in **[0.764455, 0.764556]**. It replaces the near-reducible frame ([0.752265, 0.772268]) as the lowest certified upper bound, and it is still above 3/4. The primal record also certifies a clock-only ball at 3/4 of radius `1e-13` around the centre.

The centre has two near-coincident ray pairs (largest pair overlap 0.99997), smallest contrast singular value 2.9e-7 and smallest eigenphase chord gap 0.0021. All 84 contrasts are certified invertible with simple polar spectra.

Replay with the standard library only:

~~~sh
python3 -IS verify_record.py
~~~

`make_source.py` rebuilds `record-frame.json` (rays and LP dual in the search-leader format) from `record_frame.npy`. SHA-256: `record-dual.json.gz` `27230fe3…c1f6`, `record-primal.json.gz` `cc640e95…dcd8`.

---

# Third pass: coupled splitting model over the whole two-pair stratum

`Pair-tangents.md` gives the first-order clock columns of a splitting pair through one direction `d` per pair. `coupled.py` implements that model and checks it: on three random two-pair frames the limit visibility matches real split frames to `O(t)` (for example 0.804621 against 0.804623 at `t = 1e-5`). Its replay `verify_pair_tangents.py` passes.

CMA-ES minima over the two-pair stratum, 54 real parameters (seven rays, two directions), 11 runs each (`coupled_min.py`, logs `coupled_min_*.log`):

| Library at the collision frame | Minimum found |
|---|---:|
| Coupled first-order model (one direction per pair) | 0.762709 |
| Coarse, splitting-independent (second pass) | 0.760531 |
| Only triples avoiding both repeated pairs | 0.737484 |

- The coupled minimum is below the 0.763830 reported along the earlier path. The six runs started from the record frame ended at 0.762709 to 0.763045, so the search is not fully converged.
- The fixed-only library falls below 3/4 on part of the stratum. The exact-collision certificate in `Pair-tangents.md` (0.752684 from triples avoiding both pairs) therefore does not extend across the stratum by the same library; the split clocks are needed.
- At the coupled minimiser the smallest `m_q(d)` is 0.176, so the first-order model is non-degenerate there.

## New certified frame

A finite split (`t = 3e-3`) of the coupled minimiser, enclosed with the archive tooling as before, same exact centre in both certificates:

| Bound | Value | File |
|---|---:|---|
| Upper | 763248/1000000 | `coupled-dual.json.gz`, separation at `153/200`, margin above `1/2000` |
| Lower | 152449/200000 = 0.762245 | `coupled-primal.json.gz`, 40 retained bases |

So this exact frame has 84-clock visibility in **[0.762245, 0.763248]**, the lowest certified so far. Floating-point values on the same path: 0.762886 at `t = 1e-3`, 0.762762 at `t = 3e-4`; the dual certificate failed at `t = 3e-4` (smallest contrast singular value 1.6e-10). Replay: `python3 -IS verify_coupled.py`.

## Where this leaves the universal claim

Not proven. In floating point the lowest value seen anywhere is about 0.7627, a margin of about 0.013 over 3/4. The certified pieces are isolated frames and balls of radius at most `1e-6`. No argument here covers an open region of the 20-dimensional frame space, and a covering by certified balls at this margin is out of reach by direct computation.
