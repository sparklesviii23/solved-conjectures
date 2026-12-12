/-
N22 · Compactness of the projective-simulable set (Lemma `lem:compact`).

Paper correspondence (n22-package/paper/sections/20-foundations.tex):
* `N22.isCompact_convexHull_of_isCompact` — "in a finite-dimensional real vector space the convex
  hull of a compact set is compact, by Carathéodory's theorem"
* `N22.isCompact_unitaryGroup`            — the unitary group is compact
* `N22.isCompact_LBMs`                    — the set of labelled-basis measurements is compact
* `N22.isCompact_Sim`, `N22.isClosed_Sim`, `N22.convex_Sim` — Lemma `lem:compact`
* `N22.isClosed_MeasSet`, `N22.isCompact_MeasSet` — the set of measurements is compact
  (used in Lemma `lem:helstrom`)
-/
import N22.Simulation
import Mathlib.Analysis.Convex.Caratheodory
import Mathlib.Analysis.Convex.StdSimplex
import Mathlib.Analysis.CStarAlgebra.Matrix
import Mathlib.Analysis.Matrix.Order
import Mathlib.Topology.Instances.Matrix
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

/-! ### Convex hulls of compact sets in finite dimension -/

/-- Carathéodory: in a finite-dimensional real topological vector space, the convex hull of a
compact set is compact (used in Lemma `lem:compact`). -/
theorem isCompact_convexHull_of_isCompact {E : Type*} [AddCommGroup E] [Module ℝ E]
    [TopologicalSpace E] [IsTopologicalAddGroup E] [ContinuousSMul ℝ E] [FiniteDimensional ℝ E]
    {K : Set E} (hK : IsCompact K) : IsCompact (convexHull ℝ K) := by
  rcases K.eq_empty_or_nonempty with rfl | ⟨k0, hk0⟩
  · simp
  set m := Module.finrank ℝ E + 1
  let Φ : (Fin m → ℝ) × (Fin m → E) → E := fun p => ∑ i, p.1 i • p.2 i
  have hΦ : Continuous Φ := by
    refine continuous_finsetSum _ fun i _ => ?_
    exact ((continuous_apply i).comp continuous_fst).smul ((continuous_apply i).comp continuous_snd)
  have hT : IsCompact (stdSimplex ℝ (Fin m) ×ˢ Set.pi Set.univ (fun _ : Fin m => K)) :=
    (isCompact_stdSimplex ℝ (Fin m)).prod (isCompact_univ_pi fun _ => hK)
  suffices h : convexHull ℝ K = Φ '' (stdSimplex ℝ (Fin m) ×ˢ Set.pi Set.univ (fun _ => K)) by
    rw [h]; exact hT.image hΦ
  apply Set.Subset.antisymm
  · intro y hy
    obtain ⟨ι, _, z, w, hzK, hai, hw0, hw1, hyw⟩ := eq_pos_convex_span_of_mem_convexHull hy
    have hcard : Fintype.card ι ≤ m := by
      have h1 := hai.card_le_finrank_succ
      have h2 := Submodule.finrank_le (vectorSpan ℝ (Set.range z))
      omega
    let e : ι ↪ Fin m := (Fintype.equivFin ι).toEmbedding.trans (Fin.castLEEmb hcard)
    have he : Function.Injective e := e.injective
    refine ⟨(Function.extend e w 0, Function.extend e z (fun _ => k0)), ⟨⟨?_, ?_⟩, ?_⟩, ?_⟩
    · intro j
      show 0 ≤ Function.extend e w 0 j
      by_cases hj : ∃ i, e i = j
      · obtain ⟨i, rfl⟩ := hj
        rw [he.extend_apply]; exact (hw0 i).le
      · rw [Function.extend_apply' _ _ _ hj]; simp
    · show ∑ j, Function.extend e w 0 j = 1
      rw [← hw1]
      refine (Fintype.sum_of_injective e he w _ ?_ ?_).symm
      · rintro j hj
        rw [Function.extend_apply' _ _ _ (by simpa [Set.mem_range] using hj)]; simp
      · intro i; rw [he.extend_apply]
    · intro j _
      show Function.extend e z (fun _ => k0) j ∈ K
      by_cases hj : ∃ i, e i = j
      · obtain ⟨i, rfl⟩ := hj
        rw [he.extend_apply]; exact hzK ⟨i, rfl⟩
      · rw [Function.extend_apply' _ _ _ hj]; exact hk0
    · show ∑ j, Function.extend e w 0 j • Function.extend e z (fun _ => k0) j = y
      rw [← hyw]
      refine (Fintype.sum_of_injective e he _ _ ?_ ?_).symm
      · rintro j hj
        rw [Function.extend_apply' _ _ _ (by simpa [Set.mem_range] using hj)]; simp
      · intro i; rw [he.extend_apply, he.extend_apply]
  · rintro _ ⟨⟨w, x⟩, ⟨hw, hx⟩, rfl⟩
    exact (convex_convexHull ℝ K).sum_mem (fun i _ => hw.1 i) hw.2
      (fun i _ => subset_convexHull ℝ K (hx i (Set.mem_univ i)))

variable {d : ℕ}

/-! ### The unitary group and labelled-basis measurements -/

/-- Lemma `lem:compact` (proof): the unitary group is a compact subset of `Mat d`. -/
theorem isCompact_unitaryGroup : IsCompact (unitaryGroup (Fin d) ℂ : Set (Mat d)) := by
  have hclosed : IsClosed (unitaryGroup (Fin d) ℂ : Set (Mat d)) := by
    have : (unitaryGroup (Fin d) ℂ : Set (Mat d)) = {U : Mat d | U * star U = 1} := by
      ext U; exact mem_unitaryGroup_iff
    rw [this]
    exact isClosed_eq (continuous_id.matrix_mul continuous_id.star) continuous_const
  have hbox : IsCompact (Set.pi Set.univ fun _ : Fin d =>
      Set.pi Set.univ fun _ : Fin d => Metric.closedBall (0 : ℂ) 1) :=
    isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_closedBall _ _
  refine IsCompact.of_isClosed_subset (s := (Set.pi Set.univ fun _ : Fin d =>
      Set.pi Set.univ fun _ : Fin d => Metric.closedBall (0 : ℂ) 1 : Set (Mat d))) hbox hclosed ?_
  intro U hU i _ j _
  simpa using entry_norm_bound_of_unitary hU i j

lemma continuous_colProj (j : Fin d) : Continuous fun U : Mat d => colProj U j := by
  unfold colProj
  refine continuous_matrix fun r c => ?_
  simp only [vecMulVec_apply, Pi.star_apply]
  exact (continuous_id.matrix_elem r j).mul ((continuous_id.matrix_elem c j).star)

lemma continuous_lbm {Ω : Type*} [DecidableEq Ω] (l : Fin d → Ω) :
    Continuous fun U : Mat d => lbm U l := by
  refine continuous_pi fun a => ?_
  unfold lbm
  exact continuous_finsetSum _ fun j _ => continuous_colProj j

variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

/-- Lemma `lem:compact` (proof): the set of labelled-basis measurements is compact, as the image
of `U(d) × Ω^{1,…,d}` under a continuous map. -/
theorem isCompact_LBMs : IsCompact (LBMs d Ω) := by
  have : LBMs d Ω = ⋃ l : Fin d → Ω, (fun U => lbm U l) '' (unitaryGroup (Fin d) ℂ : Set (Mat d)) := by
    ext F
    simp only [LBMs, Set.mem_ofPred_eq, Set.mem_iUnion, Set.mem_image, SetLike.mem_coe]
    constructor
    · rintro ⟨U, hU, l, rfl⟩; exact ⟨l, U, hU, rfl⟩
    · rintro ⟨l, U, hU, rfl⟩; exact ⟨U, hU, l, rfl⟩
  rw [this]
  exact isCompact_iUnion fun l => isCompact_unitaryGroup.image (continuous_lbm l)

/-- Lemma `lem:compact`: `Sim_d(Ω)` is compact. -/
theorem isCompact_Sim : IsCompact (Sim d Ω) :=
  isCompact_convexHull_of_isCompact isCompact_LBMs

/-- Lemma `lem:compact`: `Sim_d(Ω)` is closed. -/
theorem isClosed_Sim : IsClosed (Sim d Ω) :=
  isCompact_Sim.isClosed

omit [Fintype Ω] in
/-- Lemma `lem:compact`: `Sim_d(Ω)` is convex. -/
theorem convex_Sim : Convex ℝ (Sim d Ω) :=
  convex_convexHull ℝ _

/-! ### The set of measurements is compact -/

omit [DecidableEq Ω] in
/-- Lemma `lem:helstrom` (proof): the set of measurements with outcome set `Ω` is closed. -/
theorem isClosed_MeasSet : IsClosed (MeasSet d Ω) := by
  have h1 : IsClosed {F : Ω → Mat d | ∀ a, (F a).PosSemidef} := by
    have : {F : Ω → Mat d | ∀ a, (F a).PosSemidef} =
        ⋂ a, (fun F : Ω → Mat d => F a) ⁻¹' {A : Mat d | A.PosSemidef} := by
      ext F; simp
    rw [this]
    exact isClosed_iInter fun a => posSemidef_is_closed.preimage (continuous_apply a)
  have h2 : IsClosed {F : Ω → Mat d | ∑ a, F a = 1} :=
    isClosed_eq (continuous_finsetSum _ fun a _ => continuous_apply a) continuous_const
  exact h1.inter h2

/-- Entries of a positive semidefinite matrix with diagonal at most one are bounded by `2`. -/
lemma norm_apply_le_two_of_posSemidef {A : Mat d} (hA : A.PosSemidef)
    (hdiag : ∀ i, (A i i).re ≤ 1) (i j : Fin d) : ‖A i j‖ ≤ 2 := by
  have hq : ∀ x : Fin d → ℂ, 0 ≤ (star x ⬝ᵥ (A *ᵥ x)).re := fun x =>
    (Complex.nonneg_iff.mp (hA.dotProduct_mulVec_nonneg x)).1
  have hherm : ∀ r c, A c r = star (A r c) := by
    intro r c
    have := congrFun (congrFun hA.1 c) r
    simpa [conjTranspose_apply] using this.symm
  by_cases hij : i = j
  · subst hij
    have h0 := hA.diag_nonneg (i := i)
    have hre : 0 ≤ (A i i).re := (Complex.nonneg_iff.mp h0).1
    have him : (A i i).im = 0 := (Complex.nonneg_iff.mp h0).2.symm
    rw [Complex.norm_eq_sqrt_sq_add_sq, him]
    simp only [ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, add_zero]
    rw [Real.sqrt_sq hre]
    linarith [hdiag i]
  · -- quadratic forms at `e_i + u e_j`
    have hform : ∀ u : ℂ, (star (Pi.single i 1 + Pi.single j u : Fin d → ℂ) ⬝ᵥ
        (A *ᵥ (Pi.single i 1 + Pi.single j u))) =
        A i i + A i j * u + star u * A j i + star u * A j j * u := by
      intro u
      simp only [star_add, add_dotProduct, mulVec_add, dotProduct_add, Pi.star_single, star_one,
        single_dotProduct, mulVec_single, one_mul]
      simp [mul_comm]
      ring
    have hii := hA.diag_nonneg (i := i)
    have hjj := hA.diag_nonneg (i := j)
    have hiiim : (A i i).im = 0 := (Complex.nonneg_iff.mp hii).2.symm
    have hjjim : (A j j).im = 0 := (Complex.nonneg_iff.mp hjj).2.symm
    have hji := hherm i j
    have h1 := hq (Pi.single i 1 + Pi.single j 1)
    have h2 := hq (Pi.single i 1 + Pi.single j (-1))
    have h3 := hq (Pi.single i 1 + Pi.single j Complex.I)
    have h4 := hq (Pi.single i 1 + Pi.single j (-Complex.I))
    rw [hform] at h1 h2 h3 h4
    rw [hji] at h1 h2 h3 h4
    simp only [Complex.add_re, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im,
      Complex.one_re, Complex.one_im, Complex.neg_re, Complex.neg_im, Complex.I_re, Complex.I_im,
      Complex.mul_im, hjjim] at h1 h2 h3 h4
    have hre : |(A i j).re| ≤ 1 := by
      rw [abs_le]; constructor <;> nlinarith [hdiag i, hdiag j]
    have him : |(A i j).im| ≤ 1 := by
      rw [abs_le]; constructor <;> nlinarith [hdiag i, hdiag j]
    calc ‖A i j‖ ≤ |(A i j).re| + |(A i j).im| := Complex.norm_le_abs_re_add_abs_im _
      _ ≤ 2 := by linarith

omit [DecidableEq Ω] in
/-- Lemma `lem:helstrom` (proof): the set of measurements with outcome set `Ω` is compact, because
it is closed and `0 ⪯ F_a ⪯ I` bounds the entries. -/
theorem isCompact_MeasSet : IsCompact (MeasSet d Ω) := by
  have hbox : IsCompact (Set.pi Set.univ fun _ : Ω => (Set.pi Set.univ fun _ : Fin d =>
      Set.pi Set.univ fun _ : Fin d => Metric.closedBall (0 : ℂ) 2 : Set (Mat d))) :=
    isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_univ_pi fun _ =>
      isCompact_closedBall _ _
  refine IsCompact.of_isClosed_subset hbox isClosed_MeasSet ?_
  rintro F ⟨hpsd, hsum⟩ a _ i _ j _
  have hdiag : ∀ k, ((F a) k k).re ≤ 1 := by
    intro k
    have hk : (∑ b, F b) k k = 1 := by rw [hsum]; simp
    simp only [Matrix.sum_apply] at hk
    have hre : ∑ b, ((F b) k k).re = 1 := by
      have := congrArg Complex.re hk; simpa [Complex.re_sum] using this
    have hnn : ∀ b, 0 ≤ ((F b) k k).re := fun b =>
      (Complex.nonneg_iff.mp ((hpsd b).diag_nonneg (i := k))).1
    rw [← hre]
    exact Finset.single_le_sum (fun b _ => hnn b) (Finset.mem_univ a)
  simpa using norm_apply_le_two_of_posSemidef (hpsd a) hdiag i j

end N22
