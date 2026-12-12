/-
N22 · Elementary tests on a contact system in strict failure.

The statements here are phrased directly in terms of matrices, so that they do not depend on
a particular packaging of contact systems:
* costs `A : ι → Mat d` (in the paper `ι = {1, …, n}`),
* contact rays `ψ : ι → Fin d → ℂ` (unit vectors, `P_i = ψ_i ψ_i^*`),
* a labelled basis is a unitary `U` (its columns are the basis) with labels `l : Fin d → ι`.

Paper correspondence (n22-package/paper/sections/20-foundations.tex):
* `N22.surplusOf`                       — Definition `def:surplus`
* `N22.zero_cost`                       — Lemma `lem:zero-cost`
* `N22.binary_cap`, `N22.binary_cap_ratio`, `N22.binary_cap_contact`
                                        — Lemma `lem:binary-cap`
* `N22.sampling`                        — Lemma `lem:sampling`, first statement
* `N22.ternarySurplus`, `N22.sampling_ternary_average`, `N22.sampling_ternary`,
  `N22.sampling_ternary_measure`        — Lemma `lem:sampling`, second statement (`d = 3`)

Helper lemmas live in the namespace `N22.LT` to avoid clashes with other modules.
-/
import N22.Simulation
import N22.TraceOne
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.MeasureTheory.Integral.Bochner.Basic

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d : ℕ} {ι : Type*}

/-! ### Surplus of a labelled basis -/

/-- Surplus `σ(x, ℓ) = ∑_j [α s_{ℓ(j)} - x_j^* A_{ℓ(j)} x_j]` (Definition `def:surplus`) of the
labelled basis formed by the columns of `U` with labels `l`, where `s_i = tr A_i`. -/
noncomputable def surplusOf (α : ℝ) (A : ι → Mat d) (U : Mat d) (l : Fin d → ι) : ℝ :=
  ∑ j, (α * (A (l j)).trace.re
    - (star (fun r => U r j) ⬝ᵥ (A (l j) *ᵥ fun r => U r j)).re)

/-- For a unitary `U`, the diagonal entries of `A` in the basis of columns of `U` sum to
`tr A`. -/
lemma LT.sum_col_quad_eq_trace {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (A : Mat d) :
    ∑ k, star (fun r => U r k) ⬝ᵥ (A *ᵥ fun r => U r k) = A.trace := by
  have h1 : ∀ k, star (fun r => U r k) ⬝ᵥ (A *ᵥ fun r => U r k) = (Uᴴ * A * U) k k := by
    intro k
    simp only [dotProduct, mulVec, Matrix.mul_apply, conjTranspose_apply, Pi.star_apply,
      Finset.mul_sum, Finset.sum_mul, mul_assoc]
    rw [Finset.sum_comm]
  have hUU : U * Uᴴ = 1 := by
    have := mem_unitaryGroup_iff.mp hU
    simpa [Matrix.star_eq_conjTranspose] using this
  simp only [h1]
  change (Uᴴ * A * U).trace = A.trace
  rw [Matrix.trace_mul_comm, ← Matrix.mul_assoc, hUU, Matrix.one_mul]

/-- `tr(A ψ ψ^*) = ψ^* A ψ`. -/
lemma LT.trace_mul_vecMulVec_self (A : Mat d) (u : Fin d → ℂ) :
    (A * vecMulVec u (star u)).trace = star u ⬝ᵥ (A *ᵥ u) := by
  simp only [Matrix.trace, diag, Matrix.mul_apply, vecMulVec_apply, dotProduct, mulVec,
    Pi.star_apply, Finset.mul_sum]
  refine Finset.sum_congr rfl fun r _ => Finset.sum_congr rfl fun c _ => ?_
  ring

/-- If `A ψ ψ^* = 0` and `ψ^* ψ = 1`, then `A ψ = 0`. -/
lemma LT.mulVec_eq_zero_of_mul_vecMulVec {A : Mat d} {ψ : Fin d → ℂ} (hψ : star ψ ⬝ᵥ ψ = 1)
    (hA : A * vecMulVec ψ (star ψ) = 0) : A *ᵥ ψ = 0 := by
  have h : (A * vecMulVec ψ (star ψ)) *ᵥ ψ = A *ᵥ ψ := by
    rw [← mulVec_mulVec, vecMulVec_mulVec, hψ]
    simp
  rw [← h, hA, zero_mulVec]

/-! ### Zero cost (Lemma `lem:zero-cost`) -/

/-- The surplus of the labelled basis with every column labelled `i` is `(d α - 1) s_i`. -/
lemma LT.surplusOf_const {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (α : ℝ) (A : ι → Mat d)
    (i : ι) : surplusOf α A U (fun _ => i) = ((d : ℝ) * α - 1) * (A i).trace.re := by
  unfold surplusOf
  rw [Finset.sum_sub_distrib, ← Complex.re_sum, LT.sum_col_quad_eq_trace hU]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

/-- Lemma `lem:zero-cost`: in a contact system in strict failure every trace `s_i = tr A_i`
is positive. Only `A_i ⪰ 0` and strict failure are used. -/
theorem zero_cost (α : ℝ) (A : ι → Mat d) (hpsd : ∀ i, (A i).PosSemidef)
    (hfail : ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ l : Fin d → ι, surplusOf α A U l < 0) (i : ι) :
    0 < (A i).trace.re := by
  have h0 : 0 ≤ (A i).trace.re := (Complex.nonneg_iff.mp (hpsd i).trace_nonneg).1
  rcases h0.lt_or_eq with h | h
  · exact h
  · have := hfail 1 (one_mem _) (fun _ => i)
    rw [LT.surplusOf_const (one_mem _), ← h, mul_zero] at this
    exact absurd this (lt_irrefl 0)

/-! ### Binary caps (Lemma `lem:binary-cap`) -/

/-- Lemma `lem:binary-cap`, first inequality: for `i ≠ j`,
`(1 - (d-1) α) s_i - α s_j - tr(A_i P_j) > 0`, where `tr(A_i P_j) = ψ_j^* A_i ψ_j`.
Only the unit norm of `ψ_j`, the contact condition `A_j P_j = 0` and strict failure are used.
The proof (the paper's labelled basis `x_1 = ψ_j`, `ℓ(1) = j`, `ℓ(k) = i` for `k ≥ 2`) does not
use `i ≠ j`, so the statement is given for all `i, j`. -/
theorem binary_cap (α : ℝ) (A : ι → Mat d) (ψ : ι → Fin d → ℂ)
    (hunit : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1)
    (hcontact : ∀ i, A i * vecMulVec (ψ i) (star (ψ i)) = 0)
    (hfail : ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ l : Fin d → ι, surplusOf α A U l < 0)
    (i j : ι) :
    0 < (1 - ((d : ℝ) - 1) * α) * (A i).trace.re - α * (A j).trace.re
      - (star (ψ j) ⬝ᵥ (A i *ᵥ ψ j)).re := by
  classical
  -- `d ≥ 1`, since `ψ j` is a unit vector
  have hd : 0 < d := by
    rcases Nat.eq_zero_or_pos d with h | h
    · subst h
      have := hunit j
      simp [dotProduct] at this
    · exact h
  set j₀ : Fin d := ⟨0, hd⟩
  obtain ⟨U, hU, hcol⟩ := LT.exists_unitary_col (ψ j) (hunit j) j₀
  set l : Fin d → ι := fun k => if k = j₀ then j else i with hl
  have hfl := hfail U hU l
  have hAj : A j *ᵥ ψ j = 0 := LT.mulVec_eq_zero_of_mul_vecMulVec (hunit j) (hcontact j)
  -- term of the surplus with all labels `i`
  set g : Fin d → ℝ := fun k =>
    α * (A i).trace.re - (star (fun r => U r k) ⬝ᵥ (A i *ᵥ fun r => U r k)).re with hg
  set f : Fin d → ℝ := fun k =>
    α * (A (l k)).trace.re - (star (fun r => U r k) ⬝ᵥ (A (l k) *ᵥ fun r => U r k)).re with hf
  have hfg : ∀ k, f k = g k + if k = j₀ then f j₀ - g j₀ else 0 := by
    intro k
    by_cases hk : k = j₀
    · subst hk; simp
    · simp [hf, hg, hl, hk]
  have hsum_g : ∑ k, g k = (d : ℝ) * α * (A i).trace.re - (A i).trace.re := by
    simp only [hg]
    rw [Finset.sum_sub_distrib, ← Complex.re_sum, LT.sum_col_quad_eq_trace hU]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    ring
  have hf0 : f j₀ = α * (A j).trace.re := by
    simp [hf, hl, hcol, hAj]
  have hg0 : g j₀ = α * (A i).trace.re - (star (ψ j) ⬝ᵥ (A i *ᵥ ψ j)).re := by
    simp [hg, hcol]
  have hsur : surplusOf α A U l = ∑ k, f k := rfl
  rw [hsur, Finset.sum_congr rfl fun k _ => hfg k, Finset.sum_add_distrib, hsum_g,
    Finset.sum_ite_eq'] at hfl
  simp only [Finset.mem_univ, ite_true, hf0, hg0] at hfl
  linarith

/-- Lemma `lem:binary-cap`, stated with `tr(A_i P_j)` for `P_j = ψ_j ψ_j^*`. -/
theorem binary_cap_contact (α : ℝ) (A : ι → Mat d) (ψ : ι → Fin d → ℂ)
    (hunit : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1)
    (hcontact : ∀ i, A i * vecMulVec (ψ i) (star (ψ i)) = 0)
    (hfail : ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ l : Fin d → ι, surplusOf α A U l < 0)
    (i j : ι) :
    0 < (1 - ((d : ℝ) - 1) * α) * (A i).trace.re - α * (A j).trace.re
      - (A i * vecMulVec (ψ j) (star (ψ j))).trace.re := by
  rw [LT.trace_mul_vecMulVec_self]
  exact binary_cap α A ψ hunit hcontact hfail i j

/-- Lemma `lem:binary-cap`, consequences: with `A_i ⪰ 0` and `α > 0`,
`s_j < R s_i` for `R = 1/α - (d-1)`, and
`tr(A_i P_j) < (1 - (d-1) α) s_i - α s_j`. -/
theorem binary_cap_ratio (α : ℝ) (hα : 0 < α) (A : ι → Mat d) (ψ : ι → Fin d → ℂ)
    (hunit : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1)
    (hpsd : ∀ i, (A i).PosSemidef)
    (hcontact : ∀ i, A i * vecMulVec (ψ i) (star (ψ i)) = 0)
    (hfail : ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ l : Fin d → ι, surplusOf α A U l < 0)
    (i j : ι) :
    (A j).trace.re < (1 / α - ((d : ℝ) - 1)) * (A i).trace.re ∧
      (star (ψ j) ⬝ᵥ (A i *ᵥ ψ j)).re
        < (1 - ((d : ℝ) - 1) * α) * (A i).trace.re - α * (A j).trace.re := by
  have h := binary_cap α A ψ hunit hcontact hfail i j
  have hq : 0 ≤ (star (ψ j) ⬝ᵥ (A i *ᵥ ψ j)).re :=
    (Complex.nonneg_iff.mp ((hpsd i).dotProduct_mulVec_nonneg (ψ j))).1
  refine ⟨?_, by linarith⟩
  have h2 : α * (A j).trace.re < (1 - ((d : ℝ) - 1) * α) * (A i).trace.re := by linarith
  have h3 : (1 / α - ((d : ℝ) - 1)) * (A i).trace.re
      = (1 - ((d : ℝ) - 1) * α) * (A i).trace.re / α := by
    field_simp
  rw [h3, lt_div_iff₀ hα]
  linarith

/-! ### Sampling (Lemma `lem:sampling`) -/

section sampling

open MeasureTheory

/-- If `f < 0` everywhere, its integral against a probability measure is negative. -/
lemma LT.exists_nonneg_of_integral_nonneg {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (f : X → ℝ) (hint : Integrable f μ) (h : 0 ≤ ∫ x, f x ∂μ) :
    ∃ x, 0 ≤ f x := by
  by_contra hcon
  push Not at hcon
  have hpos : 0 < ∫ x, (-f) x ∂μ := by
    rw [integral_pos_iff_support_of_nonneg (fun x => by simp [(hcon x).le]) hint.neg]
    have : Function.support (-f) = Set.univ := by
      ext x; simp [(hcon x).ne]
    rw [this, measure_univ]
    exact one_pos
  simp only [Pi.neg_apply, integral_neg] at hpos
  linarith

/-- Lemma `lem:sampling`, first statement: if a probability measure on labelled bases
(a measurable family `x ↦ (U x, l x)` of unitaries and label maps, pushed forward from a
probability space) has integrable surplus with nonnegative mean, then some labelled basis has
nonnegative surplus. Equivalently, strict failure fails. -/
theorem sampling {X : Type*} [MeasurableSpace X] (μ : Measure X) [IsProbabilityMeasure μ]
    (α : ℝ) (A : ι → Mat d) (U : X → Mat d) (l : X → Fin d → ι)
    (hU : ∀ x, U x ∈ unitaryGroup (Fin d) ℂ)
    (hint : Integrable (fun x => surplusOf α A (U x) (l x)) μ)
    (hmean : 0 ≤ ∫ x, surplusOf α A (U x) (l x) ∂μ) :
    ∃ V ∈ unitaryGroup (Fin d) ℂ, ∃ l' : Fin d → ι, 0 ≤ surplusOf α A V l' := by
  obtain ⟨x, hx⟩ := LT.exists_nonneg_of_integral_nonneg μ _ hint hmean
  exact ⟨U x, hU x, l x, hx⟩

/-- Surplus `∑_k [α s_{ℓ_k} - tr(A_{ℓ_k} G_k)]` of a ternary strategy `(G_1, G_2, G_3; ℓ)`
(Lemma `lem:sampling`, `d = 3`). -/
noncomputable def ternarySurplus (α : ℝ) (A : ι → Mat 3) (G : Fin 3 → Mat 3) (l : Fin 3 → ι) :
    ℝ :=
  ∑ k, (α * (A (l k)).trace.re - (A (l k) * G k).trace.re)

/-- On a basis triple the ternary surplus is the surplus of the labelled basis. -/
lemma LT.ternarySurplus_colProj (α : ℝ) (A : ι → Mat 3) (U : Mat 3) (l : Fin 3 → ι) :
    ternarySurplus α A (fun k => colProj U k) l = surplusOf α A U l := by
  unfold ternarySurplus surplusOf colProj
  simp only [LT.trace_mul_vecMulVec_self]

/-- The ternary surplus is affine. -/
lemma LT.ternarySurplus_sum {κ : Type*} [Fintype κ] (α : ℝ) (A : ι → Mat 3) (l : Fin 3 → ι)
    (w : κ → ℝ) (hw : ∑ m, w m = 1) (z : κ → Fin 3 → Mat 3) :
    ternarySurplus α A (∑ m, w m • z m) l = ∑ m, w m * ternarySurplus α A (z m) l := by
  unfold ternarySurplus
  have hlin : ∀ k, (A (l k) * (∑ m, w m • z m) k).trace.re
      = ∑ m, w m * (A (l k) * z m k).trace.re := by
    intro k
    rw [Finset.sum_apply, Matrix.mul_sum, trace_sum, Complex.re_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    simp [Pi.smul_apply, trace_smul, Complex.real_smul]
  simp only [hlin]
  simp only [Finset.mul_sum]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun k _ => ?_
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, hw, one_mul]

/-- Lemma `lem:sampling`, second statement, first part: a ternary strategy whose effects lie
in the convex hull of basis triples has surplus equal to a finite average of labelled-basis
surpluses. -/
theorem LT.ternarySurplus_eq_average_of_mem {α : ℝ} {A : ι → Mat 3} {G : Fin 3 → Mat 3}
    (hG : G ∈ convexHull ℝ {(fun k => colProj U k) | U ∈ unitaryGroup (Fin 3) ℂ})
    (l : Fin 3 → ι) :
    ∃ (m : ℕ) (w : Fin m → ℝ) (U : Fin m → Mat 3), (∀ i, 0 ≤ w i) ∧ ∑ i, w i = 1 ∧
      (∀ i, U i ∈ unitaryGroup (Fin 3) ℂ) ∧
      ternarySurplus α A G l = ∑ i, w i * surplusOf α A (U i) l := by
  obtain ⟨κ, _, w, z, hw0, hw1, hz, hG⟩ := mem_convexHull_iff_exists_fintype.mp hG
  choose U hU hUz using hz
  set e := Fintype.equivFin κ
  refine ⟨Fintype.card κ, w ∘ e.symm, U ∘ e.symm, fun i => hw0 _, ?_, fun i => hU _, ?_⟩
  · rw [← hw1]; exact e.symm.sum_comp w
  · rw [← hG, LT.ternarySurplus_sum α A l w hw1 z]
    rw [← e.symm.sum_comp (fun m => w m * ternarySurplus α A (z m) l)]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Function.comp_apply, ← hUz, LT.ternarySurplus_colProj]

/-- Under strict failure, every ternary strategy in the convex hull of basis triples has
negative surplus. -/
theorem LT.ternarySurplus_neg_of_mem {α : ℝ} {A : ι → Mat 3} {G : Fin 3 → Mat 3}
    (hG : G ∈ convexHull ℝ {(fun k => colProj U k) | U ∈ unitaryGroup (Fin 3) ℂ})
    (l : Fin 3 → ι)
    (hfail : ∀ U ∈ unitaryGroup (Fin 3) ℂ, ∀ l : Fin 3 → ι, surplusOf α A U l < 0) :
    ternarySurplus α A G l < 0 := by
  obtain ⟨m, w, U, hw0, hw1, hU, heq⟩ := ternarySurplus_eq_average_of_mem (α := α) (A := A) hG l
  rw [heq]
  have hm : (Finset.univ : Finset (Fin m)).Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty] at h
    simp [h] at hw1
  obtain ⟨i₀, -, hi₀⟩ : ∃ i ∈ Finset.univ, 0 < w i := by
    by_contra h
    push Not at h
    have : ∑ i, w i ≤ 0 := Finset.sum_nonpos fun i hi => h i hi
    linarith
  have hlt : ∑ i, w i * surplusOf α A (U i) l < ∑ i, w i * 0 := by
    apply Finset.sum_lt_sum
    · intro i _
      exact mul_le_mul_of_nonneg_left (hfail _ (hU i) l).le (hw0 i)
    · exact ⟨i₀, Finset.mem_univ _, mul_lt_mul_of_pos_left (hfail _ (hU i₀) l) hi₀⟩
  simpa using hlt

/-- Lemma `lem:sampling`, second statement (`d = 3`), averaging form: by Lemma `lem:trace-one`
the surplus of a ternary strategy `(G₁, G₂, G₃; ℓ)` with `G_k ⪰ 0`, `tr G_k = 1`,
`∑ G_k = I` equals a finite average of surpluses of labelled bases with the same labels. -/
theorem sampling_ternary_average (α : ℝ) (A : ι → Mat 3) (G : Fin 3 → Mat 3)
    (hpsd : ∀ k, (G k).PosSemidef) (htr : ∀ k, (G k).trace = 1) (hsum : ∑ k, G k = 1)
    (l : Fin 3 → ι) :
    ∃ (m : ℕ) (w : Fin m → ℝ) (U : Fin m → Mat 3), (∀ i, 0 ≤ w i) ∧ ∑ i, w i = 1 ∧
      (∀ i, U i ∈ unitaryGroup (Fin 3) ℂ) ∧
      ternarySurplus α A G l = ∑ i, w i * surplusOf α A (U i) l :=
  LT.ternarySurplus_eq_average_of_mem (trace_one_ternary G hpsd htr hsum) l

/-- Lemma `lem:sampling`, second statement (`d = 3`): under strict failure every ternary
strategy with trace-one effects has negative surplus. -/
theorem sampling_ternary (α : ℝ) (A : ι → Mat 3)
    (hfail : ∀ U ∈ unitaryGroup (Fin 3) ℂ, ∀ l : Fin 3 → ι, surplusOf α A U l < 0)
    (G : Fin 3 → Mat 3) (hpsd : ∀ k, (G k).PosSemidef) (htr : ∀ k, (G k).trace = 1)
    (hsum : ∑ k, G k = 1) (l : Fin 3 → ι) :
    ternarySurplus α A G l < 0 :=
  LT.ternarySurplus_neg_of_mem (trace_one_ternary G hpsd htr hsum) l hfail

/-- Lemma `lem:sampling`, second statement (`d = 3`), measure form: if a probability measure on
ternary strategies (a family `x ↦ (G x; l x)` with trace-one effects, pushed forward from a
probability space) has integrable surplus with nonnegative mean, then some labelled basis has
nonnegative surplus. -/
theorem sampling_ternary_measure {X : Type*} [MeasurableSpace X] (μ : Measure X)
    [IsProbabilityMeasure μ] (α : ℝ) (A : ι → Mat 3) (G : X → Fin 3 → Mat 3)
    (l : X → Fin 3 → ι) (hpsd : ∀ x k, (G x k).PosSemidef) (htr : ∀ x k, (G x k).trace = 1)
    (hsum : ∀ x, ∑ k, G x k = 1)
    (hint : Integrable (fun x => ternarySurplus α A (G x) (l x)) μ)
    (hmean : 0 ≤ ∫ x, ternarySurplus α A (G x) (l x) ∂μ) :
    ∃ V ∈ unitaryGroup (Fin 3) ℂ, ∃ l' : Fin 3 → ι, 0 ≤ surplusOf α A V l' := by
  by_contra h
  push Not at h
  obtain ⟨x, hx⟩ := LT.exists_nonneg_of_integral_nonneg μ _ hint hmean
  exact absurd hx (not_le.mpr (sampling_ternary α A h (G x) (hpsd x) (htr x) (hsum x) (l x)))

end sampling

end N22
