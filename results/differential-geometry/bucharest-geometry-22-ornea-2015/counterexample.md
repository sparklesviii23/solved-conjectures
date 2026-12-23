# GEOMETRY-22: OVV Conjecture 1.5 on non-potential LCK manifolds

Conjecture 1.5 is stated in arXiv:1504.01501, §1.3. Let (M, ω, θ) be a compact LCK manifold with
dω = θ∧ω and dθ = 0. If ω = d_θη, where d_θ = d − θ∧, then ω = d_θ d^c_θ ψ.

There are two readings:
* Literal (structure-level): the given ω equals d_θ d^c_θ ψ.
* Weak (manifold-level): M admits some LCK metric with potential. Equivalently, M embeds in a
  linear Hopf manifold.

## Summary

1. **The literal reading is FALSE.** Counterexamples exist on Hopf manifolds with real λ: see
   `proof_attempt.md`, Theorem 3, and `hopf_counterexample.py`. I derived the same construction
   independently and re-ran that script; it passes. A Hartogs-type proof is in §5 below.
2. **No counterexample to the weak reading exists on any of the tested non-potential manifolds.**
   On each one, *no* LCK metric is d_θ-exact, for any Lee form and any Lee class, invariant or
   not. The hypothesis of the conjecture is never met, so it holds vacuously. This is proved for:
   * every Inoue surface S^0, S^+ and S^−;
   * every Oeljeklaus–Toma manifold of type (s, t) with t ≥ 1, LCK or not;
   * every compact LCK manifold that contains a rational curve, or more generally a compact
     subvariety on whose resolution θ is exact. This includes all Kato surfaces and all blow-ups.
3. **Consequence for surfaces.** The weak form holds for every compact complex surface, with one
   possible exception: minimal class VII surfaces with b_2 > 0 that contain no rational curve.
   By the GSS conjecture there are none.

## 1. Averaging (Belgun symmetrization): reduction to invariant forms

Let M = Γ\G be compact, with J left-invariant. Let X_1, …, X_n be left-invariant vector fields.
They descend to M, and their flows are right translations. G has a lattice, so G is unimodular,
the Haar measure is bi-invariant, and the flows preserve the volume: div X_i = 0.

Define μ(α)(X_{i1}, …) := ∫_M α(X_{i1}, …) dvol, with the volume normalized to 1.

* **μ commutes with d.** Write dα(X_0, …, X_k) by the Cartan formula. The terms X_i(α(…))
  integrate to −∫ α(…) div X_i = 0. The bracket terms have constant coefficients.
* **μ commutes with algebra by invariant tensors.** μ(θ∧α) = θ∧μ(α) when θ is invariant. Also
  μ(Jα) = Jμ(α).
* **μ preserves positivity.** μ(ω)(X, JX) = ∫ ω(X, JX) > 0.
* **μ is the identity on invariant forms.** Hence, for invariant θ, ω = d_θη implies
  μ(ω) = d_θ μ(η).

Reducing the Lee form. A conformal change ω' = e^{−f}ω changes θ to θ − df. It preserves
d_θ-exactness: e^{−f} d_θη = d_{θ−df}(e^{−f}η). It also preserves having a potential
(ψ ↦ e^{−f}ψ).

In every example below, H^1(M; R) is spanned by invariant closed forms. Here
H^1 = Hom(Γ, R), because G is contractible.
* OT, Γ = O_K ⋊ U: for u ∈ U \ {1}, (u − 1)O_K has finite index in O_K and lies in [Γ, Γ]. So
  Hom(Γ, R) = Hom(U, R) = R^s = span{[dt_j]}.
* Inoue S^0 and S^±: the monodromy matrix has no eigenvalue 1. The central translation is a
  commutator. So H^1 = R[e^1].

Therefore every LCK metric is conformal to one with invariant Lee form θ_0. If it were
d_θ-exact, μ of it would be a **left-invariant**, positive, d_{θ_0}-exact LCK form. So it is
enough to exclude invariant ones, for every closed invariant θ.

## 2. The obstruction (exact, all closed invariant θ at once)

**Lemma.** Suppose X ≠ 0 with X, JX ∈ [g, g] and [X, JX] = 0. Then every closed invariant θ
vanishes on [g, g], and for every invariant η

    d_θη(X, JX) = −η([X, JX]) − θ(X)η(JX) + θ(JX)η(X) = 0.

A positive (1,1)-form has ω(X, JX) > 0. So no invariant d_θ-exact form is positive.

`lck_solvmanifolds.py` verifies this exactly in sympy. Everything is symbolic: all closed θ, all
η, and all structure parameters. It first checks d² = 0 and integrability of J. It then prints
d_θ(η) in general and evaluates it on (X, JX). The output is in `run_lck.log`.

| algebra | structure | X, JX | d_θη(X,JX) | invariant LCK found (positive, checked) |
|---|---|---|---|---|
| S^0 (any λ = arg β / log α) | de2=−e12, de3=½e13+λe14, de4=½e14−λe13 | X3, X4 | 0 | θ=e1, ω=w1 e12 + w4 e34 (forced: θ=e1) |
| S^+ (κ = Im t / log α) | de2=−e12, de3=e13, de4=e23; J: e2+ie1, e4+i(e3+κe1) | X4, X3 | 0 | κ=0: θ=e1, ω=w1e12+w3/2(e14−e23)+w4e34; κ≠0: none (all solutions degenerate) |
| OT (2,1), symbolic b | de_{2j}=−e_{2j−1,2j}, dζ=Σ(½−ib_j)dt_j∧ζ | X5, X6 | 0 | θ=dt1+dt2 forced; 2-parameter family, minors [1,1,3/4,9/16,9/16,9/16] |
| OT (3,1), symbolic b | same | X7, X8 | 0 | θ=Σdt_j forced; minors all > 0 |
| OT (2,2), symbolic a, b | two ζ's | X5,X6 and X7,X8 | 0 | (not needed) |

The LCK families also confirm that the LCK structures are genuine:
* For S^0 and OT (s,1), the Lee coefficients are forced: the e_{2j−1}∧ζ∧ζ̄ coefficient of
  dω − θ∧ω is (1 − c_j).
* For S^+, the computation finds no invariant LCK metric when κ ≠ 0. This matches Belgun: S^+
  with t ∉ R is not LCK.

Model checks (`group_checks.py`, output in `run_group.log`):
* **S^+ group.** G_κ = {w ↦ e^s w + a, z ↦ z + bw + c + iκs} with a, b, c real. It is a group
  acting simply transitively and holomorphically on H×C. It contains every S^+ lattice
  (g_0: z ↦ z + t, g_i with a_i, b_i, c_i real). The invariant coframe (e1, e2, y·dm, du − m dx),
  with m = (v − κ log y)/y, has the stated structure equations, and dw, dz are (1,0).
* **S^0.** The analogous check passes.
* **S^−.** S^− has an unramified double cover of type S^+, generated by g_0², g_i. A d_θ-exact
  LCK metric would pull back to one on that cover, so S^− is excluded too.

Number-field data (`ot_numberfields.py`, output in `run_ot_fields.log`):
* **Type (2,1).** K = Q(2^{1/4}), units −(1+α)² and 2α³−2α−1, U = their squares. det T = 51.79.
  b = (0.28556…, −0.28556…).
* **Type (3,1).** K = Q(α) with α⁵ − 4α + 2 = 0 (3 real places, 1 complex pair). Units
  α⁴+α³−α²−α−1, α−1 and α²+α−1, squared. det T = 89.09. b = (0.06933…, 0.35945…, 0.50936…).

The norm check Σ_j log σ_j + 2 log|σ_c| = 0 holds; this is the constraint Re ψ = −½Σt_j used in
the algebra. The obstruction does not depend on b, so it covers every number field and every
admissible U.

**Theorem A.** No LCK metric on any Inoue surface (S^0, S^+, S^−) or on any OT manifold of
type (s, t ≥ 1) is d_θ-exact, for any Lee form. Conjecture 1.5 holds vacuously there, in both
readings.

## 3. Subvariety obstruction (non-homogeneous examples: Kato surfaces etc.)

**Theorem B.** Let (M, ω, θ) be compact LCK. Let Z ⊂ M be a compact complex subvariety of
dimension p ≥ 1 with a resolution ν: Z̃ → Z such that ν*θ is exact. Then ω is not d_θ-exact.

*Proof.* Suppose ω = d_θη. Then ω^p = d_{pθ}(η∧ω^{p−1}): expand using dω = θ∧ω. Write
ν*θ = dg. Then e^{−pg} ν*ω^p = d(e^{−pg} ν*(η∧ω^{p−1})). Stokes on the compact manifold Z̃
gives ∫ e^{−pg} ν*ω^p = 0. But ν*ω^p ≥ 0, and it is > 0 on the open dense set where ν is an
immersion. Contradiction. ∎

Rational curves satisfy the hypothesis automatically, since H^1(P^1) = 0. This gives:
* **Kato (GSS) surfaces.** Including Enoki, Inoue–Hirzebruch and intermediate surfaces: they
  contain b_2 rational curves, so none carries a d_θ-exact LCK metric.
* **Blow-ups.** A blow-up of an LCK manifold at a point contains P^1, so it carries none either.
* **Consistency check.** Hopf surfaces contain only elliptic curves, on which θ has a nonzero
  period. They do carry d_θ-exact LCK metrics, as the theorem allows.

## 4. Surfaces

Run through the classification of compact complex surfaces with odd b_1:
* **Kodaira and properly elliptic surfaces, and all Hopf surfaces.** These are LCK with potential
  (Vaisman, or Hopf).
* **Inoue surfaces.** Theorem A.
* **Non-minimal surfaces, and Kato surfaces.** Theorem B.
* **Class VII with b_2 = 0.** These are Hopf or Inoue (Bogomolov, Li–Yau–Zheng, Teleman), so they
  are covered above.

The only surfaces left are minimal class VII surfaces with b_2 > 0 and no rational curve. The GSS
conjecture says there are none; Teleman proved this for b_2 = 1. **Hence the weak form holds for
every compact complex surface outside that conjecturally empty class.** The classification facts
used here are standard and are not re-proved in this note.

## 5. The literal reading (independent check of Theorem 3 of proof_attempt.md)

Set M = (C²∖0)/⟨z ↦ λz⟩ with 0 < λ < 1, φ_0 = |z|², ω_0 = dd^cφ_0/φ_0 and θ = −d log φ_0.
Let ℓ = log|z|²/log λ², so ℓ∘τ = ℓ + 1. Put f = z_1z_2·ℓ. Then:
* b = ∂̄f is ∂̄-closed and has weight λ²;
* Ω_1 = d(b + b̄) = ∂∂̄(f − f̄) is a real closed (1,1)-form of weight λ², and Ω_1/φ_0 descends
  to M;
* ω_ε = (dd^cφ_0 + εΩ_1)/φ_0 is LCK for small ε, with Lee form θ, and it is d_θ-exact.

Suppose ω_ε = d_θd^c_θψ. Then εΩ_1 = i∂∂̄G with G∘τ = λ²G. So G − 2ε Im f is pluriharmonic on
C²∖0, hence equals Re H with H entire (simple connectivity and Hartogs). The z_1z_2-coefficient
of H∘τ − λ²H is (λ² − λ²)h_{11} = 0. But it must equal −2iελ² ≠ 0. Contradiction.

This is the same mechanism as `proof_attempt.md`, Theorem 3. It reflects the paper's own
exceptional set at a = 1: z_1z_2 has exactly the Lee weight λ².

## Replay

    cd 
    PY=python
    $PY -u lck_solvmanifolds.py   # -> run_lck.log, ends "ALL OBSTRUCTION CHECKS PASS: True"
    $PY -u group_checks.py        # -> run_group.log, "ALL GROUP CHECKS PASS: True"
    $PY -u ot_numberfields.py     # -> run_ot_fields.log
    $PY -u hopf_counterexample.py # literal-form counterexample of proof_attempt.md

## Status and gaps

* **Literal form.** Disproved, with an explicit certificate.
* **Weak form.** Not disproved. It holds vacuously on all Inoue, all OT and all Kato-type
  manifolds, and on all surfaces except the GSS-open class.
* **Open cases for the weak form.**
  * Non-potential LCK manifolds of dimension ≥ 3 that contain no θ-exact subvariety and are not
    OT-type solvmanifolds. Examples: OT-like solvmanifolds where the Lemma's hypothesis fails,
    and LCK manifolds without homogeneous structure.
  * Class VII surfaces with b_2 > 0 and no rational curve, if any exist.
* **Next test.** Search unimodular solvable Lie algebras with lattices and LCK structures for
  which no X with X, JX ∈ [g,g] and [X,JX] = 0 exists, and for which μ-exactness is not excluded.
  Any positive invariant (1,1)-form in d_θ(g*) on such an algebra, on a manifold that is not LCK
  with potential, would refute the weak form.
