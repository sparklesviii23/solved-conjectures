/-
N22 · Auxiliary lemmas for the contact reduction (Theorem `thm:contact-reduction`).

* `N22.exists_herm_witness` — Step 1: a real-linear functional on tuples of matrices is represented
  on Hermitian tuples by a Hermitian witness through the trace pairing `∑_a Re tr(W_a X_a)`.
* `N22.trace_mul_depol`, `N22.isHermitian_depol` — Lemma `lem:depol-algebra` items 1–2.
* `N22.eq_sum_eigenvalues_smul_colProj` — Step 4: spectral splitting.
* `N22.linearIndependent_of_affineIndependent` — Step 5: affine independence in the trace-one
  hyperplane is linear independence.
* `N22.card_le_sq_of_linearIndependent` — Step 5: `dim_ℝ Herm_d = d²` bound.
-/
import N22.ReductionDefs
import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.Matrix.Spectrum

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d : ℕ}

/-- `Mat d` is a locally convex real space (it is a product of copies of `ℂ`). -/
instance instLocallyConvexSpaceMat : LocallyConvexSpace ℝ (Mat d) :=
  inferInstanceAs (LocallyConvexSpace ℝ (Fin d → Fin d → ℂ))

/-! ### Representation of a functional by a Hermitian witness -/

section witness

variable {Ω : Type*} [Fintype Ω]

lemma re_trace_hermPart_mul {W X : Mat d} (hX : X.IsHermitian) :
    (trace (hermPart W * X)).re = (trace (W * X)).re := by
  have h : trace (Wᴴ * X) = star (trace (W * X)) := by
    rw [← trace_conjTranspose, conjTranspose_mul, hX.eq, trace_mul_comm]
  simp only [hermPart, smul_mul_assoc, add_mul, trace_smul, trace_add, h, Complex.smul_re,
    Complex.add_re, Complex.star_def, Complex.conj_re, smul_eq_mul]
  ring

/-- Step 1 of Theorem `thm:contact-reduction`: every real-linear functional on `Ω → Mat d` is, on
Hermitian tuples, the trace pairing with a Hermitian tuple. -/
theorem exists_herm_witness (f : (Ω → Mat d) →ₗ[ℝ] ℝ) :
    ∃ W : Ω → Mat d, (∀ a, (W a).IsHermitian) ∧
      ∀ X : Ω → Mat d, (∀ a, (X a).IsHermitian) → f X = ∑ a, (trace (W a * X a)).re := by
  classical
  let e : Ω → Fin d → Fin d → ℂ → (Ω → Mat d) := fun a i j z => Pi.single a (Matrix.single i j z)
  let W0 : Ω → Mat d := fun a => Matrix.of fun k l =>
    ((f (e a l k 1) : ℝ) : ℂ) - Complex.I * ((f (e a l k Complex.I) : ℝ) : ℂ)
  have hdecomp : ∀ X : Ω → Mat d, X = ∑ a, ∑ i, ∑ j,
      ((X a i j).re • e a i j 1 + (X a i j).im • e a i j Complex.I) := by
    intro X
    funext b
    ext r s
    simp only [e, Finset.sum_apply, Pi.add_apply, Pi.smul_apply, Matrix.sum_apply,
      Matrix.add_apply, Matrix.smul_apply, Pi.single_apply]
    simp only [apply_ite (fun M : Mat d => M r s), Matrix.zero_apply, Matrix.single_apply,
      smul_ite, smul_zero, ite_and, Finset.sum_add_distrib]
    simp [Finset.sum_ite_eq, Complex.real_smul]
  have hf : ∀ X : Ω → Mat d, f X = ∑ a, (trace (W0 a * X a)).re := by
    intro X
    conv_lhs => rw [hdecomp X]
    simp only [map_sum, map_add, map_smul, smul_eq_mul]
    refine Finset.sum_congr rfl fun a _ => ?_
    simp only [trace, diag, Matrix.mul_apply, Complex.re_sum, W0, Matrix.of_apply]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [Complex.mul_re, Complex.sub_re, Complex.sub_im, Complex.ofReal_re,
      Complex.ofReal_im, Complex.mul_im, Complex.I_re, Complex.I_im]
    ring
  refine ⟨fun a => hermPart (W0 a), fun a => hermPart_isHermitian _, fun X hX => ?_⟩
  rw [hf X]
  exact Finset.sum_congr rfl fun a _ => (re_trace_hermPart_mul (hX a)).symm

end witness

/-! ### Depolarization -/

lemma isHermitian_depol (v : ℝ) {X : Mat d} (hX : X.IsHermitian) : (depol d v X).IsHermitian := by
  have htr : star X.trace = X.trace := by rw [← trace_conjTranspose, hX.eq]
  unfold depol
  refine IsHermitian.add ?_ ?_
  · show ((v : ℂ) • X)ᴴ = (v : ℂ) • X
    rw [conjTranspose_smul, hX.eq, Complex.star_def, Complex.conj_ofReal]
  · show ((((1 - v) / d : ℝ) : ℂ) • (X.trace • (1 : Mat d)))ᴴ = _
    rw [conjTranspose_smul, conjTranspose_smul, conjTranspose_one, htr, Complex.star_def,
      Complex.conj_ofReal]

/-- Lemma `lem:depol-algebra`, item 2: `tr(Y D_v(X)) = tr(D_v(Y) X)`. -/
lemma trace_mul_depol (v : ℝ) (X Y : Mat d) :
    trace (Y * depol d v X) = trace (depol d v Y * X) := by
  unfold depol
  simp only [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, mul_one, one_mul, trace_add,
    trace_smul, smul_eq_mul]
  ring

/-- `v Re tr(W Q) = Re tr(D_v(W) Q) - α Re tr(D_v W)` when `tr Q = 1`. -/
lemma mul_re_trace_eq [NeZero d] (v : ℝ) (W Q : Mat d) (hQ : Q.trace = 1) :
    v * (trace (W * Q)).re
      = (trace (depol d v W * Q)).re - offset d v * (trace (depol d v W)).re := by
  rw [trace_depol]
  unfold depol offset
  simp only [add_mul, smul_mul_assoc, one_mul, trace_add, trace_smul, hQ, smul_eq_mul,
    Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, mul_one, zero_mul,
    sub_zero]
  ring

/-! ### Spectral splitting -/

lemma eq_sum_eigenvalues_smul_colProj {M : Mat d} (hM : M.IsHermitian) :
    M = ∑ k, hM.eigenvalues k • colProj (hM.eigenvectorUnitary : Mat d) k := by
  conv_lhs => rw [hM.spectral_theorem, Unitary.conjStarAlgAut_apply]
  ext r c
  simp only [Matrix.mul_apply, Matrix.diagonal, Matrix.of_apply, Function.comp_apply,
    Matrix.sum_apply, Matrix.smul_apply, colProj_apply, Matrix.star_apply]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.sum_eq_single k]
  · simp only [ite_true, Complex.real_smul]
    simp [RCLike.ofReal, mul_comm, mul_assoc]
  · intro j _ hj; simp [hj]
  · simp

lemma colProj_eigenvectorUnitary {M : Mat d} (hM : M.IsHermitian) (k : Fin d) :
    colProj (hM.eigenvectorUnitary : Mat d) k
      = vecMulVec ⇑(hM.eigenvectorBasis k) (star ⇑(hM.eigenvectorBasis k)) := rfl

lemma mul_colProj_eq_zero {M A : Mat d} (hM : M.IsHermitian) (hAM : A * M = 0) (k : Fin d)
    (hk : hM.eigenvalues k ≠ 0) : A * colProj (hM.eigenvectorUnitary : Mat d) k = 0 := by
  rw [colProj_eigenvectorUnitary, mul_vecMulVec]
  have h1 : A *ᵥ (M *ᵥ ⇑(hM.eigenvectorBasis k)) = 0 := by
    rw [mulVec_mulVec, hAM, zero_mulVec]
  rw [hM.mulVec_eigenvectorBasis, mulVec_smul] at h1
  have h2 : A *ᵥ ⇑(hM.eigenvectorBasis k) = 0 := (smul_eq_zero.mp h1).resolve_left hk
  rw [h2, zero_vecMulVec]

lemma colProj_unit {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (j : Fin d) :
    star (fun r => U r j) ⬝ᵥ (fun r => U r j) = 1 := by
  have h := trace_colProj hU j
  rwa [colProj, trace_vecMulVec, dotProduct_comm] at h

/-! ### Affine and linear independence; the dimension bound -/

/-- Step 5 of Theorem `thm:contact-reduction`: in the trace-one hyperplane, affine independence
implies linear independence. -/
lemma linearIndependent_of_affineIndependent {ι : Type*} [Fintype ι] {z : ι → Mat d}
    (hz : AffineIndependent ℝ z) (htr : ∀ i, (z i).trace = 1) : LinearIndependent ℝ z := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hsum : ∑ i, g i = 0 := by
    have := congrArg (fun X : Mat d => (X.trace).re) hg
    simpa [trace_sum, trace_smul, htr, Complex.re_sum] using this
  have := hz Finset.univ g hsum
    (by rw [Finset.weightedVSub_eq_linear_combination _ hsum]; exact hg)
  exact fun i => this i (Finset.mem_univ i)

/-- The real subspace of Hermitian matrices. -/
def hermSubmodule (d : ℕ) : Submodule ℝ (Mat d) where
  carrier := {X | X.IsHermitian}
  add_mem' hX hY := IsHermitian.add hX hY
  zero_mem' := isHermitian_zero
  smul_mem' r X hX := by
    show (r • X)ᴴ = r • X
    rw [conjTranspose_smul, hX.eq, star_trivial]

/-- A real-linear map that is injective on Hermitian matrices. -/
noncomputable def hermCoords (d : ℕ) : Mat d →ₗ[ℝ] (Fin d × Fin d → ℝ) where
  toFun X := fun ij => if ij.1 ≤ ij.2 then (X ij.1 ij.2).re else (X ij.2 ij.1).im
  map_add' X Y := by
    funext ij; simp only [Matrix.add_apply, Complex.add_re, Complex.add_im, Pi.add_apply]
    split_ifs <;> rfl
  map_smul' r X := by
    funext ij
    simp only [Matrix.smul_apply, Complex.smul_re, Complex.smul_im, Pi.smul_apply, smul_eq_mul,
      RingHom.id_apply]
    split_ifs <;> rfl

lemma eq_zero_of_hermCoords_eq_zero {X : Mat d} (hX : X.IsHermitian) (h : hermCoords d X = 0) :
    X = 0 := by
  have hc : ∀ i j, (if i ≤ j then (X i j).re else (X j i).im) = 0 := fun i j =>
    congrFun h (i, j)
  have hherm : ∀ i j, X j i = star (X i j) := by
    intro i j
    have := congrFun (congrFun hX.eq j) i
    simpa [conjTranspose_apply] using this.symm
  have hle : ∀ i j, i ≤ j → X i j = 0 := by
    intro i j hij
    apply Complex.ext
    · simpa [hij] using hc i j
    · rcases eq_or_lt_of_le hij with rfl | hlt
      · have := congrArg Complex.im (hherm i i)
        simp only [Complex.star_def, Complex.conj_im] at this
        simp only [Complex.zero_im]; linarith
      · simpa [not_le.mpr hlt] using hc j i
  ext i j
  rcases le_total i j with hij | hji
  · exact hle i j hij
  · rw [hherm j i, hle j i hji, star_zero]; rfl

/-- Step 5 of Theorem `thm:contact-reduction`: linearly independent Hermitian matrices number at
most `d²`, because `dim_ℝ Herm_d = d²`. -/
theorem card_le_sq_of_linearIndependent {n : ℕ} {P : Fin n → Mat d} (hP : LinearIndependent ℝ P)
    (hH : ∀ i, (P i).IsHermitian) : n ≤ d ^ 2 := by
  have hspan : Submodule.span ℝ (Set.range P) ≤ hermSubmodule d := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    exact hH i
  have hdisj : Disjoint (Submodule.span ℝ (Set.range P)) (LinearMap.ker (hermCoords d)) := by
    rw [Submodule.disjoint_def]
    intro X hX hker
    exact eq_zero_of_hermCoords_eq_zero (hspan hX) hker
  have hli := hP.map hdisj
  have := hli.fintype_card_le_finrank
  simpa [Module.finrank_fintype_fun_eq_card, Fintype.card_prod, Fintype.card_fin, sq] using this

end N22
