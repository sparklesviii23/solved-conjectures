/-
N22 · Trace-one ternary effects (Lemma `lem:trace-one`).

Paper correspondence (n22-package/paper/sections/20-foundations.tex):
* `N22.trace_one_ternary`         — Lemma `lem:trace-one` with `t = 1`
* `N22.trace_one_ternary_general` — Lemma `lem:trace-one` for arbitrary `t`

Helper lemmas live in the namespace `N22.LT` to avoid clashes with other modules.

Proof outline, following the paper. The set `T` of trace-one triples is compact and convex,
so by Krein–Milman it is the closure of the convex hull of its extreme points. The set `B` of
basis triples is compact, hence so is its convex hull (Carathéodory). It therefore suffices that
every extreme point of `T` lies in `conv B`:
* if every effect of a triple has two positive eigenvalues, the nine traceless Hermitian
  matrices supported on the corresponding two-dimensional eigenspaces are linearly dependent in
  the eight-dimensional space of traceless Hermitian `3 × 3` matrices, and the dependency gives a
  perturbation `G ± ε X` inside `T`, so the triple is not extreme;
* if some effect is a rank-one projector `x x^*`, the triple is an explicit convex combination of
  basis triples (spectral decomposition of a second effect).
-/
import N22.Simulation
import Mathlib.Analysis.Convex.KreinMilman
import Mathlib.Analysis.Convex.Caratheodory
import Mathlib.Analysis.Convex.StdSimplex
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Analysis.Matrix.Order
import Mathlib.Analysis.CStarAlgebra.Matrix
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Topology.Algebra.Module.FiniteDimension
import Mathlib.Analysis.LocallyConvex.Basic
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional

namespace N22.LT

open Matrix
open scoped BigOperators ComplexOrder

/-! ### Convex hulls of compact sets in finite dimension -/

/-- In a finite-dimensional real topological vector space the convex hull of a compact set is
compact (Carathéodory's theorem). -/
theorem isCompact_convexHull {E : Type*} [AddCommGroup E] [Module ℝ E]
    [TopologicalSpace E] [IsTopologicalAddGroup E] [ContinuousSMul ℝ E] [FiniteDimensional ℝ E]
    {K : Set E} (hK : IsCompact K) : IsCompact (convexHull ℝ K) := by
  set N := Module.finrank ℝ E + 1
  let f : (n : ℕ) → (Fin n → ℝ) × (Fin n → E) → E := fun n p => ∑ i, p.1 i • p.2 i
  have hrepr : convexHull ℝ K = ⋃ n ∈ Set.Iic N,
      f n '' (stdSimplex ℝ (Fin n) ×ˢ Set.univ.pi fun _ => K) := by
    apply Set.Subset.antisymm
    · intro x hx
      obtain ⟨ι, _, z, w, hz, hai, hw0, hw1, hx⟩ := eq_pos_convex_span_of_mem_convexHull hx
      have hcard : Fintype.card ι ≤ N :=
        hai.card_le_finrank_succ.trans (Nat.add_le_add_right (Submodule.finrank_le _) 1)
      set e := Fintype.equivFin ι
      simp only [Set.mem_iUnion, Set.mem_Iic]
      refine ⟨Fintype.card ι, hcard, (w ∘ e.symm, z ∘ e.symm),
        ⟨⟨fun i => (hw0 _).le, ?_⟩, fun i _ => hz ⟨_, rfl⟩⟩, ?_⟩
      · rw [← hw1]; exact e.symm.sum_comp w
      · simp only [f]; rw [← hx]; exact e.symm.sum_comp (fun i => w i • z i)
    · simp only [Set.iUnion_subset_iff]
      rintro n - _ ⟨⟨w, z⟩, ⟨hw, hz⟩, rfl⟩
      exact (convex_convexHull ℝ K).sum_mem (fun i _ => hw.1 i) hw.2
        (fun i _ => subset_convexHull ℝ K (hz i trivial))
  rw [hrepr]
  refine (Set.finite_Iic N).isCompact_biUnion fun n _ => ?_
  refine ((isCompact_stdSimplex ℝ (Fin n)).prod (isCompact_univ_pi fun _ => hK)).image ?_
  fun_prop

/-! ### Columns of unitary matrices -/

variable {d : ℕ}

/-- The columns of a unitary matrix are orthonormal. -/
lemma col_dot_col {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (a b : Fin d) :
    star (fun r => U r a) ⬝ᵥ (fun r => U r b) = if a = b then 1 else 0 := by
  have h := congrFun (congrFun (mem_unitaryGroup_iff'.mp hU) a) b
  rw [Matrix.mul_apply, Matrix.one_apply] at h
  rw [← h]
  simp [dotProduct, Matrix.star_apply]

/-- An orthonormal pair of vectors can be completed to a unitary matrix with prescribed
positions of the two columns. -/
lemma exists_unitary_two_cols (x y : Fin d → ℂ) (hx : star x ⬝ᵥ x = 1) (hy : star y ⬝ᵥ y = 1)
    (hxy : star x ⬝ᵥ y = 0) {a b : Fin d} (hab : a ≠ b) :
    ∃ U ∈ unitaryGroup (Fin d) ℂ, (fun r => U r a) = x ∧ (fun r => U r b) = y := by
  classical
  have hyx : star y ⬝ᵥ x = 0 := by
    have h : star y ⬝ᵥ x = star (star x ⬝ᵥ y) := by
      simp [dotProduct, star_sum, mul_comm]
    rw [h, hxy, star_zero]
  set v : Fin d → EuclideanSpace ℂ (Fin d) :=
    fun j => WithLp.toLp 2 (if j = a then x else y) with hv
  have hon : Orthonormal ℂ (({a, b} : Set (Fin d)).domRestrict v) := by
    rw [orthonormal_iff_ite]
    rintro ⟨i, hi⟩ ⟨j, hj⟩
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hi hj
    simp only [Set.domRestrict_apply, hv, Subtype.mk.injEq]
    rw [EuclideanSpace.inner_toLp_toLp, dotProduct_comm]
    rcases hi with rfl | rfl <;> rcases hj with rfl | rfl
    · simp [hx]
    · simp [hab, hab.symm, hxy]
    · simp [hab.symm, hyx]
    · simp [hab.symm, hy]
  obtain ⟨B, hB⟩ := Orthonormal.exists_orthonormalBasis_extension_of_card_eq (by simp) hon
  refine ⟨Matrix.of fun r j => (B j) r, ?_, ?_, ?_⟩
  · rw [mem_unitaryGroup_iff']
    ext i j
    have h := (orthonormal_iff_ite.mp B.orthonormal) i j
    rw [EuclideanSpace.inner_eq_star_dotProduct] at h
    simp only [Matrix.mul_apply, Matrix.star_apply, Matrix.of_apply, Matrix.one_apply]
    rw [← h, dotProduct_comm]
    simp [dotProduct]
  · funext r
    simp [hB a (by simp), hv]
  · funext r
    simp [hB b (by simp), hv, hab.symm]

/-- A unit vector is the column `j₀` of some unitary matrix. -/
lemma exists_unitary_col (ψ : Fin d → ℂ) (hψ : star ψ ⬝ᵥ ψ = 1) (j₀ : Fin d) :
    ∃ U ∈ unitaryGroup (Fin d) ℂ, (fun r => U r j₀) = ψ := by
  classical
  set v : Fin d → EuclideanSpace ℂ (Fin d) := fun _ => WithLp.toLp 2 ψ with hv
  have hon : Orthonormal ℂ (({j₀} : Set (Fin d)).domRestrict v) := by
    rw [orthonormal_iff_ite]
    rintro ⟨i, hi⟩ ⟨j, hj⟩
    simp only [Set.mem_singleton_iff] at hi hj
    subst hi; subst hj
    simp only [hv, ite_true]
    rw [EuclideanSpace.inner_toLp_toLp, dotProduct_comm]
    exact hψ
  obtain ⟨b, hb⟩ := Orthonormal.exists_orthonormalBasis_extension_of_card_eq
    (by simp) hon
  refine ⟨Matrix.of fun r j => (b j) r, ?_, ?_⟩
  · rw [mem_unitaryGroup_iff']
    ext i j
    have h := (orthonormal_iff_ite.mp b.orthonormal) i j
    rw [EuclideanSpace.inner_eq_star_dotProduct] at h
    simp only [Matrix.mul_apply, Matrix.star_apply, Matrix.of_apply, Matrix.one_apply]
    rw [← h, dotProduct_comm]
    simp [dotProduct]
  · funext r
    simp [hb j₀ rfl, hv]

/-! ### Spectral decomposition as a sum of column projectors -/

/-- Spectral theorem: a Hermitian matrix is `∑_m λ_m u_m u_m^*` for the columns `u_m` of its
eigenvector unitary. -/
lemma eq_sum_colProj {G : Mat d} (hG : G.IsHermitian) :
    G = ∑ m, ((hG.eigenvalues m : ℝ) : ℂ) • colProj (hG.eigenvectorUnitary : Mat d) m := by
  conv_lhs => rw [hG.spectral_theorem, Unitary.conjStarAlgAut_apply]
  ext r c
  simp only [Matrix.mul_apply, Matrix.diagonal_apply, Matrix.sum_apply, Matrix.smul_apply,
    colProj_apply, Function.comp_apply, Matrix.star_apply, smul_eq_mul, mul_ite, mul_zero,
    Finset.sum_ite_eq', Finset.mem_univ, ite_true, RCLike.ofReal_eq_complex_ofReal]
  refine Finset.sum_congr rfl fun m _ => ?_
  ring

lemma eigenvectorUnitary_mem {G : Mat d} (hG : G.IsHermitian) :
    (hG.eigenvectorUnitary : Mat d) ∈ unitaryGroup (Fin d) ℂ :=
  hG.eigenvectorUnitary.2

lemma sum_eigenvalues {G : Mat d} (hG : G.IsHermitian) :
    ∑ m, hG.eigenvalues m = G.trace.re := by
  rw [hG.trace_eq_sum_eigenvalues]
  simp

/-! ### The sets `T` (trace-one triples) and `B` (basis triples) -/

/-- Triples of positive semidefinite trace-one matrices summing to the identity. -/
def TrT : Set (Fin 3 → Mat 3) :=
  {G | (∀ k, (G k).PosSemidef) ∧ (∀ k, (G k).trace = 1) ∧ ∑ k, G k = 1}

/-- Ordered triples `(x₁x₁^*, x₂x₂^*, x₃x₃^*)` of an orthonormal basis (columns of a unitary). -/
def BasT : Set (Fin 3 → Mat 3) :=
  {(fun k => colProj U k) | U ∈ unitaryGroup (Fin 3) ℂ}

lemma convex_TrT : Convex ℝ TrT := by
  intro F hF G hG a b ha hb hab
  refine ⟨fun k => ?_, fun k => ?_, ?_⟩
  · have h1 : (a • F k).PosSemidef := (hF.1 k).smul ha
    have h2 : (b • G k).PosSemidef := (hG.1 k).smul hb
    simpa [Pi.add_apply, Pi.smul_apply] using h1.add h2
  · simp only [Pi.add_apply, Pi.smul_apply, trace_add, trace_smul, hF.2.1 k, hG.2.1 k]
    rw [← add_smul, hab, one_smul]
  · simp only [Pi.add_apply, Pi.smul_apply, Finset.sum_add_distrib, ← Finset.smul_sum,
      hF.2.2, hG.2.2]
    rw [← add_smul, hab, one_smul]

lemma isClosed_posSemidef : IsClosed {M : Mat d | M.PosSemidef} := by
  have : {M : Mat d | M.PosSemidef} =
      {M | Mᴴ = M} ∩ ⋂ x : Fin d → ℂ, {M | 0 ≤ star x ⬝ᵥ (M *ᵥ x)} := by
    ext M
    simp only [Set.mem_ofPred_eq, Set.mem_inter_iff, Set.mem_iInter,
      posSemidef_iff_dotProduct_mulVec, IsHermitian]
  rw [this]
  refine IsClosed.inter (isClosed_eq (by fun_prop) continuous_id) (isClosed_iInter fun x => ?_)
  exact isClosed_le continuous_const (by fun_prop)

lemma isClosed_TrT : IsClosed TrT := by
  have h1 : IsClosed {G : Fin 3 → Mat 3 | ∀ k, (G k).PosSemidef} := by
    have : {G : Fin 3 → Mat 3 | ∀ k, (G k).PosSemidef} =
        ⋂ k, (fun G : Fin 3 → Mat 3 => G k) ⁻¹' {M : Mat 3 | M.PosSemidef} := by
      ext G; simp
    rw [this]
    exact isClosed_iInter fun k => IsClosed.preimage (by fun_prop) isClosed_posSemidef
  have h2 : IsClosed {G : Fin 3 → Mat 3 | ∀ k, (G k).trace = 1} := by
    have : {G : Fin 3 → Mat 3 | ∀ k, (G k).trace = 1} =
        ⋂ k, {G : Fin 3 → Mat 3 | (G k).trace = 1} := by
      ext G; simp
    rw [this]
    exact isClosed_iInter fun k => isClosed_eq (by fun_prop) continuous_const
  have h3 : IsClosed {G : Fin 3 → Mat 3 | ∑ k, G k = 1} :=
    isClosed_eq (by fun_prop) continuous_const
  exact h1.inter (h2.inter h3)

/-- Entries of a positive semidefinite matrix are bounded by its trace. -/
lemma norm_apply_le_of_posSemidef {G : Mat d} (hG : G.PosSemidef) (i j : Fin d) :
    ‖G i j‖ ≤ G.trace.re := by
  classical
  have hspec := eq_sum_colProj hG.1
  set U := (hG.1.eigenvectorUnitary : Mat d)
  have hU : U ∈ unitaryGroup (Fin d) ℂ := eigenvectorUnitary_mem hG.1
  rw [← sum_eigenvalues hG.1]
  conv_lhs => rw [hspec]
  rw [Matrix.sum_apply]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun m _ => ?_)
  rw [Matrix.smul_apply, colProj_apply, norm_smul, norm_mul, norm_star, Complex.norm_real,
    Real.norm_of_nonneg (hG.eigenvalues_nonneg m)]
  have h1 := entry_norm_bound_of_unitary hU i m
  have h2 := entry_norm_bound_of_unitary hU j m
  have h3 := hG.eigenvalues_nonneg m
  calc hG.1.eigenvalues m * (‖U i m‖ * ‖U j m‖) ≤ hG.1.eigenvalues m * (1 * 1) := by
        gcongr
    _ = hG.1.eigenvalues m := by ring

lemma isCompact_TrT : IsCompact TrT := by
  have hbox : IsCompact (Set.univ.pi fun _ : Fin 3 =>
      ((Set.univ.pi fun _ : Fin 3 => Set.univ.pi fun _ : Fin 3 => Metric.closedBall (0 : ℂ) 1)
        : Set (Mat 3))) :=
    isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_univ_pi fun _ =>
      isCompact_closedBall 0 1
  refine hbox.of_isClosed_subset isClosed_TrT ?_
  intro G hG
  simp only [Set.mem_pi, Set.mem_univ, true_implies, Metric.mem_closedBall, dist_zero_right]
  intro k i j
  have := norm_apply_le_of_posSemidef (hG.1 k) i j
  rwa [hG.2.1 k, Complex.one_re] at this

lemma isCompact_unitary : IsCompact (unitaryGroup (Fin d) ℂ : Set (Mat d)) := by
  have hbox : IsCompact ((Set.univ.pi fun _ : Fin d => Set.univ.pi fun _ : Fin d =>
      Metric.closedBall (0 : ℂ) 1) : Set (Mat d)) :=
    isCompact_univ_pi fun _ => isCompact_univ_pi fun _ => isCompact_closedBall 0 1
  have hcl : IsClosed (unitaryGroup (Fin d) ℂ : Set (Mat d)) := by
    have : (unitaryGroup (Fin d) ℂ : Set (Mat d)) = {U | star U * U = 1} := by
      ext U; exact mem_unitaryGroup_iff'
    rw [this]
    exact isClosed_eq (by fun_prop) continuous_const
  refine hbox.of_isClosed_subset hcl ?_
  intro U hU
  simp only [Set.mem_pi, Set.mem_univ, true_implies, Metric.mem_closedBall, dist_zero_right]
  exact fun i j => entry_norm_bound_of_unitary hU i j

lemma continuous_colProjTriple : Continuous fun U : Mat 3 => fun k : Fin 3 => colProj U k := by
  refine continuous_pi fun k => continuous_matrix fun r c => ?_
  simp only [colProj_apply]
  fun_prop

lemma isCompact_BasT : IsCompact BasT := by
  have : BasT = (fun U : Mat 3 => fun k : Fin 3 => colProj U k) ''
      (unitaryGroup (Fin 3) ℂ : Set (Mat 3)) := by
    ext G; simp [BasT]
  rw [this]
  exact isCompact_unitary.image continuous_colProjTriple

lemma isClosed_convexHull_BasT : IsClosed (convexHull ℝ BasT) :=
  (isCompact_convexHull isCompact_BasT).isClosed

/-! ### Rank-one effects -/

lemma sum_fin_three_rot {M : Type*} [AddCommMonoid M] (f : Fin 3 → M) (k₀ : Fin 3) :
    ∑ k, f k = f k₀ + f (k₀ + 1) + f (k₀ + 2) := by
  fin_cases k₀ <;> simp [Fin.sum_univ_three] <;> abel

lemma fin_three_cover (k₀ k : Fin 3) : k = k₀ ∨ k = k₀ + 1 ∨ k = k₀ + 2 := by
  fin_cases k₀ <;> fin_cases k <;> decide

lemma fin_three_ne (k₀ : Fin 3) :
    k₀ ≠ k₀ + 1 ∧ k₀ ≠ k₀ + 2 ∧ k₀ + 1 ≠ k₀ + 2 := by
  fin_cases k₀ <;> decide

/-- `x^* (v v^*) x = |v^* x|^2`. -/
lemma quad_vecMulVec (x v : Fin d → ℂ) :
    star x ⬝ᵥ (vecMulVec v (star v) *ᵥ x) = ((Complex.normSq (star v ⬝ᵥ x) : ℝ) : ℂ) := by
  rw [dotProduct_mulVec, vecMul_vecMulVec, smul_dotProduct, smul_eq_mul,
    Complex.normSq_eq_conj_mul_self]
  congr 1
  simp [dotProduct, map_sum, mul_comm]

lemma dotProduct_vecMulVec_self (x : Fin d → ℂ) (hx : star x ⬝ᵥ x = 1) :
    star x ⬝ᵥ (vecMulVec x (star x) *ᵥ x) = 1 := by
  rw [quad_vecMulVec, hx]
  simp

/-- If one effect of a trace-one triple is a rank-one projector `x x^*`, the triple is a convex
combination of basis triples. -/
lemma mem_convexHull_of_rankOne {G : Fin 3 → Mat 3} (hG : G ∈ TrT) {k₀ : Fin 3}
    {x : Fin 3 → ℂ} (hx : star x ⬝ᵥ x = 1) (hk : G k₀ = vecMulVec x (star x)) :
    G ∈ convexHull ℝ BasT := by
  classical
  obtain ⟨hka, hkb, hab⟩ := fin_three_ne k₀
  set a : Fin 3 := k₀ + 1 with ha
  set b : Fin 3 := k₀ + 2 with hb
  have hsum3 : G k₀ + G a + G b = 1 := by rw [← hG.2.2, sum_fin_three_rot G k₀]
  -- spectral decomposition of `G a`
  have hHa := (hG.1 a).1
  set μ := hHa.eigenvalues with hμ
  set V := (hHa.eigenvectorUnitary : Mat 3) with hVdef
  have hV : V ∈ unitaryGroup (Fin 3) ℂ := eigenvectorUnitary_mem hHa
  have hspec : G a = ∑ m, ((μ m : ℝ) : ℂ) • colProj V m := eq_sum_colProj hHa
  have hμ0 : ∀ m, 0 ≤ μ m := (hG.1 a).eigenvalues_nonneg
  have hμ1 : ∑ m, μ m = 1 := by
    rw [hμ, sum_eigenvalues, hG.2.1 a, Complex.one_re]
  -- `x^* G_a x = 0`
  have hxa : star x ⬝ᵥ (G a *ᵥ x) = 0 := by
    have htot : star x ⬝ᵥ ((G k₀ + G a + G b) *ᵥ x) = 1 := by rw [hsum3, one_mulVec, hx]
    rw [add_mulVec, add_mulVec, dotProduct_add, dotProduct_add, hk,
      dotProduct_vecMulVec_self x hx] at htot
    have h1 := Complex.nonneg_iff.mp ((hG.1 a).dotProduct_mulVec_nonneg x)
    have h2 := Complex.nonneg_iff.mp ((hG.1 b).dotProduct_mulVec_nonneg x)
    have hre := congrArg Complex.re htot
    have him := congrArg Complex.im htot
    simp only [Complex.add_re, Complex.one_re, Complex.add_im, Complex.one_im] at hre him
    apply Complex.ext
    · simp only [Complex.zero_re]; linarith
    · simp only [Complex.zero_im]; linarith
  -- the eigenvectors with positive weight are orthogonal to `x`
  have horth : ∀ m, μ m ≠ 0 → star x ⬝ᵥ (fun r => V r m) = 0 := by
    intro m hm
    have hq : star x ⬝ᵥ (G a *ᵥ x)
        = ((∑ m, μ m * Complex.normSq (star (fun r => V r m) ⬝ᵥ x) : ℝ) : ℂ) := by
      rw [hspec, Matrix.sum_mulVec, dotProduct_sum]
      push_cast
      refine Finset.sum_congr rfl fun m _ => ?_
      rw [smul_mulVec, dotProduct_smul, colProj, quad_vecMulVec, smul_eq_mul]
    rw [hxa] at hq
    have hq' : ∑ m, μ m * Complex.normSq (star (fun r => V r m) ⬝ᵥ x) = 0 := by
      exact_mod_cast hq.symm
    have hterm := (Finset.sum_eq_zero_iff_of_nonneg (fun m _ =>
      mul_nonneg (hμ0 m) (Complex.normSq_nonneg _))).mp hq' m (Finset.mem_univ _)
    rcases mul_eq_zero.mp hterm with h | h
    · exact absurd h hm
    · rw [Complex.normSq_eq_zero] at h
      rw [← star_star (star x ⬝ᵥ _), star_dotProduct, star_star, h, star_zero]
  -- completion of `x`, `V_m` to unitaries
  have hW : ∀ m, ∃ W ∈ unitaryGroup (Fin 3) ℂ,
      μ m ≠ 0 → (fun r => W r k₀) = x ∧ (fun r => W r a) = (fun r => V r m) := by
    intro m
    by_cases hm : μ m = 0
    · exact ⟨1, one_mem _, fun h => absurd hm h⟩
    · obtain ⟨W, hW, h1, h2⟩ := exists_unitary_two_cols x (fun r => V r m) hx
        (by simpa using col_dot_col hV m m) (horth m hm) hka
      exact ⟨W, hW, fun _ => ⟨h1, h2⟩⟩
  choose W hWu hWc using hW
  have hcol0 : ∀ m, μ m • colProj (W m) k₀ = μ m • vecMulVec x (star x) := by
    intro m
    by_cases hm : μ m = 0
    · simp [hm]
    · rw [colProj, (hWc m hm).1]
  have hcola : ∀ m, μ m • colProj (W m) a = μ m • colProj V m := by
    intro m
    by_cases hm : μ m = 0
    · simp [hm]
    · rw [colProj, (hWc m hm).2, colProj]
  have hcolb : ∀ m, μ m • colProj (W m) b
      = μ m • (1 - vecMulVec x (star x) - colProj V m) := by
    intro m
    have h3 : colProj (W m) k₀ + colProj (W m) a + colProj (W m) b = 1 := by
      rw [← sum_colProj (hWu m), sum_fin_three_rot (fun k => colProj (W m) k) k₀]
    rw [smul_sub, smul_sub, ← hcol0 m, ← hcola m, ← smul_sub, ← smul_sub]
    congr 1
    rw [← h3]; abel
  have hGa : ∑ m, μ m • colProj V m = G a := by
    rw [hspec]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [Complex.coe_smul]
  have heq : G = ∑ m, μ m • (fun k => colProj (W m) k) := by
    funext k
    rw [Finset.sum_apply]
    simp only [Pi.smul_apply]
    rcases fin_three_cover k₀ k with rfl | rfl | rfl
    · rw [Finset.sum_congr rfl fun m _ => hcol0 m, ← Finset.sum_smul, hμ1, one_smul, hk]
    · rw [Finset.sum_congr rfl fun m _ => hcola m, hGa]
    · rw [Finset.sum_congr rfl fun m _ => hcolb m]
      simp only [smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, hμ1, one_smul, hGa, ← hk]
      rw [← hsum3]; abel
  rw [heq]
  exact (convex_convexHull ℝ _).sum_mem (fun m _ => hμ0 m) hμ1
    (fun m _ => subset_convexHull ℝ _ ⟨W m, hWu m, rfl⟩)

/-- Rank-one matrix `u u^*`. -/
noncomputable def rk1 (u : Fin 3 → ℂ) : Mat 3 := vecMulVec u (star u)

/-- Three traceless Hermitian matrices supported on `span {e, f}`. -/
noncomputable def pert (e f : Fin 3 → ℂ) : Fin 3 → Mat 3 :=
  ![rk1 e - rk1 f, rk1 (e + f) - rk1 (e - f),
    rk1 (e + Complex.I • f) - rk1 (e - Complex.I • f)]

lemma rk1_add_sub (e f : Fin 3 → ℂ) : rk1 (e + f) + rk1 (e - f) = (2 : ℝ) • (rk1 e + rk1 f) := by
  ext r c
  simp [rk1, vecMulVec_apply]
  ring

lemma rk1_add_sub_I (e f : Fin 3 → ℂ) :
    rk1 (e + Complex.I • f) + rk1 (e - Complex.I • f) = (2 : ℝ) • (rk1 e + rk1 f) := by
  ext r c
  simp [rk1, vecMulVec_apply]
  ring_nf
  simp [Complex.I_sq]

lemma rk1_psd (u : Fin 3 → ℂ) : (rk1 u).PosSemidef := posSemidef_vecMulVec_self_star u

lemma pert_psd (e f : Fin 3 → ℂ) {c : ℝ} (s : Fin 3 → ℝ) (hs : ∀ t, |s t| ≤ c / 6) :
    (c • (rk1 e + rk1 f) + ∑ t, s t • pert e f t).PosSemidef := by
  have hQ := rk1_add_sub e f
  have hR := rk1_add_sub_I e f
  have hid : c • (rk1 e + rk1 f) + ∑ t, s t • pert e f t =
      (c / 3 + s 0) • rk1 e + (c / 3 - s 0) • rk1 f + (c / 6 + s 1) • rk1 (e + f)
      + (c / 6 - s 1) • rk1 (e - f) + (c / 6 + s 2) • rk1 (e + Complex.I • f)
      + (c / 6 - s 2) • rk1 (e - Complex.I • f) := by
    rw [Fin.sum_univ_three]
    simp only [pert, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.head_cons, Matrix.tail_cons]
    linear_combination (norm := module) (-(c / 6)) • hQ + (-(c / 6)) • hR
  rw [hid]
  have h0 := abs_le.mp (hs 0)
  have h1 := abs_le.mp (hs 1)
  have h2 := abs_le.mp (hs 2)
  refine ((((((rk1_psd _).smul ?_).add ((rk1_psd _).smul ?_)).add ((rk1_psd _).smul ?_)).add
    ((rk1_psd _).smul ?_)).add ((rk1_psd _).smul ?_)).add ((rk1_psd _).smul ?_) <;> linarith

/-- Real coordinates on traceless Hermitian `3 × 3` matrices. -/
noncomputable def coordL : Mat 3 →ₗ[ℝ] (Fin 8 → ℝ) where
  toFun X := ![(X 0 1).re, (X 0 1).im, (X 0 2).re, (X 0 2).im, (X 1 2).re, (X 1 2).im,
    (X 0 0).re, (X 1 1).re]
  map_add' X Y := by ext i; fin_cases i <;> simp
  map_smul' r X := by ext i; fin_cases i <;> simp

lemma eq_zero_of_coordL {X : Mat 3} (hH : X.IsHermitian) (htr : X.trace = 0)
    (hL : coordL X = 0) : X = 0 := by
  have c : ∀ i, coordL X i = 0 := fun i => by rw [hL]; rfl
  have c0 := c 0; have c1 := c 1; have c2 := c 2; have c3 := c 3
  have c4 := c 4; have c5 := c 5; have c6 := c 6; have c7 := c 7
  simp [coordL] at c0 c1 c2 c3 c4 c5 c6 c7
  have hh : ∀ i j, star (X j i) = X i j := fun i j => hH.apply i j
  have d0 := congrArg Complex.im (hh 0 0)
  have d1 := congrArg Complex.im (hh 1 1)
  have d2 := congrArg Complex.im (hh 2 2)
  have o10r := congrArg Complex.re (hh 1 0)
  have o10i := congrArg Complex.im (hh 1 0)
  have o20r := congrArg Complex.re (hh 2 0)
  have o20i := congrArg Complex.im (hh 2 0)
  have o21r := congrArg Complex.re (hh 2 1)
  have o21i := congrArg Complex.im (hh 2 1)
  rw [trace_fin_three] at htr
  have tr := congrArg Complex.re htr
  simp at d0 d1 d2 o10r o10i o20r o20i o21r o21i tr
  ext i j
  fin_cases i <;> fin_cases j <;> apply Complex.ext <;> simp <;> linarith

lemma rk1_isHermitian (u : Fin 3 → ℂ) : (rk1 u).IsHermitian := (rk1_psd u).1

lemma pert_isHermitian (e f : Fin 3 → ℂ) (t : Fin 3) : (pert e f t).IsHermitian := by
  fin_cases t <;> simp only [pert] <;> simp <;>
    exact (rk1_isHermitian _).sub (rk1_isHermitian _)

lemma trace_rk1 (u : Fin 3 → ℂ) : (rk1 u).trace = star u ⬝ᵥ u := by
  rw [rk1, trace_vecMulVec, dotProduct_comm]

lemma bil_rk1 (w u z : Fin 3 → ℂ) :
    star w ⬝ᵥ (rk1 u *ᵥ z) = (star w ⬝ᵥ u) * (star u ⬝ᵥ z) := by
  rw [rk1, dotProduct_mulVec, vecMul_vecMulVec, smul_dotProduct, smul_eq_mul]

section ortho
variable {e f : Fin 3 → ℂ}

lemma trace_pert (he : star e ⬝ᵥ e = 1) (hf : star f ⬝ᵥ f = 1)
    (hef : star e ⬝ᵥ f = 0) (hfe : star f ⬝ᵥ e = 0) (t : Fin 3) : (pert e f t).trace = 0 := by
  fin_cases t <;> simp [pert, trace_rk1, star_add, star_sub, star_smul, dotProduct_add,
    add_dotProduct, dotProduct_sub, sub_dotProduct, dotProduct_smul, smul_dotProduct,
    he, hf, hef, hfe]

lemma pert_ee (he : star e ⬝ᵥ e = 1) (hef : star e ⬝ᵥ f = 0) (hfe : star f ⬝ᵥ e = 0)
    (t : Fin 3) : star e ⬝ᵥ (pert e f t *ᵥ e) = if t = 0 then 1 else 0 := by
  fin_cases t <;> simp [pert, sub_mulVec, dotProduct_sub, bil_rk1, star_add, star_sub,
    star_smul, dotProduct_add, add_dotProduct, dotProduct_sub, sub_dotProduct, dotProduct_smul,
    smul_dotProduct, he, hef, hfe]

lemma pert_ef (he : star e ⬝ᵥ e = 1) (hf : star f ⬝ᵥ f = 1) (hef : star e ⬝ᵥ f = 0)
    (t : Fin 3) : star e ⬝ᵥ (pert e f t *ᵥ f) = ![0, 2, -2 * Complex.I] t := by
  fin_cases t <;> simp [pert, sub_mulVec, dotProduct_sub, bil_rk1, star_add, star_sub,
    star_smul, dotProduct_add, add_dotProduct, dotProduct_sub, sub_dotProduct, dotProduct_smul,
    smul_dotProduct, he, hf, hef] <;> ring

lemma pert_indep (he : star e ⬝ᵥ e = 1) (hf : star f ⬝ᵥ f = 1)
    (hef : star e ⬝ᵥ f = 0) (hfe : star f ⬝ᵥ e = 0)
    (g : Fin 3 → ℝ) (h : ∑ t, g t • pert e f t = 0) : ∀ t, g t = 0 := by
  have h1 : star e ⬝ᵥ ((∑ t, g t • pert e f t) *ᵥ e) = (g 0 : ℂ) := by
    rw [Matrix.sum_mulVec, dotProduct_sum]
    simp only [smul_mulVec, dotProduct_smul, pert_ee he hef hfe, Fin.sum_univ_three]
    simp
  have h2 : star e ⬝ᵥ ((∑ t, g t • pert e f t) *ᵥ f) = 2 * (g 1 : ℂ) - 2 * Complex.I * g 2 := by
    rw [Matrix.sum_mulVec, dotProduct_sum]
    simp only [smul_mulVec, dotProduct_smul, pert_ef he hf hef, Fin.sum_univ_three]
    simp [Complex.real_smul]
    ring
  rw [h, zero_mulVec, dotProduct_zero] at h1 h2
  have g0 : g 0 = 0 := by exact_mod_cast h1.symm
  have g1 := congrArg Complex.re h2
  have g2 := congrArg Complex.im h2
  simp at g1 g2
  intro t
  fin_cases t
  · exact g0
  · simp; linarith
  · simp; linarith

end ortho

/-- Removing `c (u_a u_a^* + u_b u_b^*)` from a positive semidefinite matrix whose eigenvalues at
`a ≠ b` are at least `c` keeps it positive semidefinite. -/
lemma psd_sub_two {G : Mat 3} (hG : G.PosSemidef) {a b : Fin 3} (hab : a ≠ b) {c : ℝ}
    (hca : c ≤ hG.1.eigenvalues a) (hcb : c ≤ hG.1.eigenvalues b) :
    (G - c • (rk1 (fun r => (hG.1.eigenvectorUnitary : Mat 3) r a)
      + rk1 (fun r => (hG.1.eigenvectorUnitary : Mat 3) r b))).PosSemidef := by
  classical
  set U := (hG.1.eigenvectorUnitary : Mat 3)
  set μ := hG.1.eigenvalues
  set μ' : Fin 3 → ℝ := fun m => μ m - (if m = a then c else 0) - (if m = b then c else 0)
  have hμ' : ∀ m, 0 ≤ μ' m := by
    intro m
    have := hG.eigenvalues_nonneg m
    simp only [μ']
    by_cases hma : m = a
    · subst hma; simp [hab]; linarith
    · by_cases hmb : m = b
      · subst hmb; simp [hma]; linarith
      · simp [hma, hmb]; linarith
  have hspec : G = ∑ m, μ m • colProj U m := by
    conv_lhs => rw [eq_sum_colProj hG.1]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [Complex.coe_smul]
  have heq : G - c • (rk1 (fun r => U r a) + rk1 (fun r => U r b)) = ∑ m, μ' m • colProj U m := by
    rw [hspec]
    simp only [μ', sub_smul, Finset.sum_sub_distrib, ite_smul, zero_smul, Finset.sum_ite_eq',
      Finset.mem_univ, ite_true, smul_add]
    rw [sub_sub]
    rfl
  rw [heq]
  exact posSemidef_sum _ fun m _ => (colProj_posSemidef U m).smul (hμ' m)

lemma isHermitian_finset_sum {ι : Type*} (s : Finset ι) {A : ι → Mat 3}
    (h : ∀ i ∈ s, (A i).IsHermitian) : (∑ i ∈ s, A i).IsHermitian :=
  Finset.sum_induction _ IsHermitian (fun _ _ h1 h2 => h1.add h2) isHermitian_zero h

/-- Lemma `lem:trace-one`, dimension count: a trace-one triple in which every effect has two
positive eigenvalues is not an extreme point. -/
lemma not_mem_extremePoints {G : Fin 3 → Mat 3} (hG : G ∈ TrT)
    (h2 : ∀ k, ∃ a b, a ≠ b ∧ 0 < (hG.1 k).1.eigenvalues a ∧ 0 < (hG.1 k).1.eigenvalues b) :
    G ∉ TrT.extremePoints ℝ := by
  classical
  intro hext
  choose a b hab ha hb using h2
  let U : Fin 3 → Mat 3 := fun k => ((hG.1 k).1.eigenvectorUnitary : Mat 3)
  have hU : ∀ k, U k ∈ unitaryGroup (Fin 3) ℂ := fun k => eigenvectorUnitary_mem _
  let e : Fin 3 → Fin 3 → ℂ := fun k r => U k r (a k)
  let f : Fin 3 → Fin 3 → ℂ := fun k r => U k r (b k)
  have he : ∀ k, star (e k) ⬝ᵥ e k = 1 := fun k => by
    simpa using col_dot_col (hU k) (a k) (a k)
  have hf : ∀ k, star (f k) ⬝ᵥ f k = 1 := fun k => by
    simpa using col_dot_col (hU k) (b k) (b k)
  have hef : ∀ k, star (e k) ⬝ᵥ f k = 0 := fun k => by
    simpa [hab k] using col_dot_col (hU k) (a k) (b k)
  have hfe : ∀ k, star (f k) ⬝ᵥ e k = 0 := fun k => by
    simpa [(hab k).symm] using col_dot_col (hU k) (b k) (a k)
  -- nine traceless Hermitian matrices in an eight-dimensional space
  let N : Fin 3 × Fin 3 → Mat 3 := fun p => pert (e p.1) (f p.1) p.2
  have hdep : ¬ LinearIndependent ℝ (fun p => coordL (N p)) := by
    intro hli
    have := hli.fintype_card_le_finrank
    simp at this
  rw [Fintype.linearIndependent_iff] at hdep
  push Not at hdep
  obtain ⟨g, hg, p₀, hp₀⟩ := hdep
  let X : Fin 3 → Mat 3 := fun k => ∑ t, g (k, t) • pert (e k) (f k) t
  have htrX : ∀ k, (X k).trace = 0 := by
    intro k
    simp only [X, trace_sum, trace_smul, trace_pert (he k) (hf k) (hef k) (hfe k), smul_zero,
      Finset.sum_const_zero]
  have hXsum : ∑ k, X k = 0 := by
    have hZ : ∑ p, g p • N p = ∑ k, X k := Fintype.sum_prod_type _
    have hH : (∑ p, g p • N p).IsHermitian :=
      isHermitian_finset_sum _ fun p _ => (pert_isHermitian _ _ _).smul (IsSelfAdjoint.all _)
    have htr : (∑ p, g p • N p).trace = 0 := by
      rw [hZ, trace_sum]
      simp [htrX]
    have hL : coordL (∑ p, g p • N p) = 0 := by
      rw [map_sum]
      simpa [map_smul] using hg
    rw [← hZ]
    exact eq_zero_of_coordL hH htr hL
  have hXne : X p₀.1 ≠ 0 := by
    intro h0
    exact hp₀ (pert_indep (he _) (hf _) (hef _) (hfe _) (fun t => g (p₀.1, t)) h0 p₀.2)
  -- size of the perturbation
  let c : Fin 3 → ℝ := fun k =>
    min ((hG.1 k).1.eigenvalues (a k)) ((hG.1 k).1.eigenvalues (b k))
  have hc : ∀ k, 0 < c k := fun k => lt_min (ha k) (hb k)
  let M : ℝ := ∑ p, |g p| + 1
  have hM : 0 < M := by positivity
  let cmin : ℝ := Finset.univ.inf' Finset.univ_nonempty c
  have hcmin : 0 < cmin := (Finset.lt_inf'_iff _).mpr fun k _ => hc k
  let ε : ℝ := cmin / (6 * M)
  have hε : 0 < ε := by positivity
  have hsmall : ∀ s : ℝ, |s| ≤ ε → ∀ k t, |s * g (k, t)| ≤ c k / 6 := by
    intro s hs k t
    have hg1 : |g (k, t)| ≤ M := by
      have := Finset.single_le_sum (f := fun p => |g p|) (fun p _ => abs_nonneg _)
        (Finset.mem_univ (k, t))
      simp only [M]; linarith
    have hck : cmin ≤ c k := Finset.inf'_le _ (Finset.mem_univ k)
    rw [abs_mul]
    calc |s| * |g (k, t)| ≤ ε * M := mul_le_mul hs hg1 (abs_nonneg _) hε.le
      _ = cmin / 6 := by simp only [ε]; field_simp
      _ ≤ c k / 6 := by linarith
  have hmem : ∀ s : ℝ, |s| ≤ ε → G + s • X ∈ TrT := by
    intro s hs
    refine ⟨fun k => ?_, fun k => ?_, ?_⟩
    · have hY := psd_sub_two (hG.1 k) (hab k) (c := c k) (min_le_left _ _) (min_le_right _ _)
      have hZ := pert_psd (e k) (f k) (c := c k) (fun t => s * g (k, t)) (hsmall s hs k)
      have hsplit : (G + s • X) k = (G k - c k • (rk1 (e k) + rk1 (f k)))
          + (c k • (rk1 (e k) + rk1 (f k)) + ∑ t, (s * g (k, t)) • pert (e k) (f k) t) := by
        simp only [Pi.add_apply, Pi.smul_apply, X, Finset.smul_sum, smul_smul]
        abel
      rw [hsplit]
      exact hY.add hZ
    · simp [trace_add, trace_smul, hG.2.1 k, htrX k]
    · simp [Finset.sum_add_distrib, ← Finset.smul_sum, hG.2.2, hXsum]
  have hseg : G ∈ openSegment ℝ (G + ε • X) (G + (-ε) • X) := by
    refine ⟨1 / 2, 1 / 2, by norm_num, by norm_num, by norm_num, ?_⟩
    rw [smul_add, smul_add, smul_smul, smul_smul]
    rw [show (1 / 2 : ℝ) * -ε = -((1 / 2) * ε) by ring, neg_smul]
    rw [add_add_add_comm, ← add_smul]
    norm_num
  have hfix := (mem_extremePoints.mp hext).2 _ (hmem ε (by rw [abs_of_pos hε]))
    _ (hmem (-ε) (by rw [abs_neg, abs_of_pos hε])) hseg
  have h1 : ε • X = 0 := by
    have := hfix.1
    rwa [add_eq_left] at this
  have hX0 : X = 0 := (smul_eq_zero.mp h1).resolve_left hε.ne'
  exact hXne (congrFun hX0 p₀.1)


/-! ### Extreme points and the conclusion -/

/-- Every extreme point of the set of trace-one triples is a convex combination of basis
triples. -/
lemma extremePoints_subset : TrT.extremePoints ℝ ⊆ convexHull ℝ BasT := by
  intro G hext
  have hG := hext.1
  by_cases h2 : ∀ k, ∃ a b, a ≠ b ∧ 0 < (hG.1 k).1.eigenvalues a ∧ 0 < (hG.1 k).1.eigenvalues b
  · exact absurd hext (not_mem_extremePoints hG h2)
  · push Not at h2
    obtain ⟨k, hk⟩ := h2
    have hμ0 := (hG.1 k).eigenvalues_nonneg
    have hμ1 : ∑ m, (hG.1 k).1.eigenvalues m = 1 := by
      rw [sum_eigenvalues, hG.2.1 k, Complex.one_re]
    obtain ⟨m, hm⟩ : ∃ m, 0 < (hG.1 k).1.eigenvalues m := by
      by_contra h
      push Not at h
      have : ∑ m, (hG.1 k).1.eigenvalues m ≤ 0 := Finset.sum_nonpos fun m _ => h m
      linarith
    have hzero : ∀ m', m' ≠ m → (hG.1 k).1.eigenvalues m' = 0 := fun m' hne =>
      le_antisymm (hk m m' hne.symm hm) (hμ0 m')
    have hμm : (hG.1 k).1.eigenvalues m = 1 := by
      rw [← hμ1, Finset.sum_eq_single m (fun m' _ hne => hzero m' hne) (by simp)]
    have hUm := eigenvectorUnitary_mem (hG.1 k).1
    have hGk : G k = vecMulVec (fun r => ((hG.1 k).1.eigenvectorUnitary : Mat 3) r m)
        (star fun r => ((hG.1 k).1.eigenvectorUnitary : Mat 3) r m) := by
      refine (eq_sum_colProj (hG.1 k).1).trans ?_
      rw [Finset.sum_eq_single m (fun m' _ hne => by simp [hzero m' hne]) (by simp)]
      simp [hμm, colProj]
    exact mem_convexHull_of_rankOne hG (by simpa using col_dot_col hUm m m) hGk

end N22.LT

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

/-- Lemma `lem:trace-one` (`t = 1`): three positive semidefinite `3 × 3` matrices with trace one
summing to the identity form a convex combination of ordered triples `(x₁x₁^*, x₂x₂^*, x₃x₃^*)`
of orthonormal bases (columns of unitary matrices). -/
theorem trace_one_ternary (G : Fin 3 → Mat 3) (hpsd : ∀ k, (G k).PosSemidef)
    (htr : ∀ k, (G k).trace = 1) (hsum : ∑ k, G k = 1) :
    G ∈ convexHull ℝ {(fun k => colProj U k) | U ∈ unitaryGroup (Fin 3) ℂ} := by
  have hG : G ∈ LT.TrT := ⟨hpsd, htr, hsum⟩
  have : LocallyConvexSpace ℝ (Fin 3 → Mat 3) :=
    inferInstanceAs (LocallyConvexSpace ℝ (Fin 3 → Fin 3 → Fin 3 → ℂ))
  have hKM := closure_convexHull_extremePoints LT.isCompact_TrT LT.convex_TrT
  have hsub : closure (convexHull ℝ (LT.TrT.extremePoints ℝ)) ⊆ convexHull ℝ LT.BasT :=
    closure_minimal (convexHull_min LT.extremePoints_subset (convex_convexHull ℝ _))
      LT.isClosed_convexHull_BasT
  rw [hKM] at hsub
  exact hsub hG

/-- Lemma `lem:trace-one` (general `t`): if `G₁, G₂, G₃ ⪰ 0` on `ℂ^3` have
`tr G₁ = tr G₂ = tr G₃ = t` and `G₁ + G₂ + G₃ = t I`, then `(G₁, G₂, G₃)` is a nonnegative
combination, with total weight `t`, of ordered basis triples `(x₁x₁^*, x₂x₂^*, x₃x₃^*)`. -/
theorem trace_one_ternary_general (t : ℝ) (G : Fin 3 → Mat 3) (hpsd : ∀ k, (G k).PosSemidef)
    (htr : ∀ k, (G k).trace = (t : ℂ)) (hsum : ∑ k, G k = t • (1 : Mat 3)) :
    ∃ (m : ℕ) (w : Fin m → ℝ) (U : Fin m → Mat 3), (∀ i, 0 ≤ w i) ∧ ∑ i, w i = t ∧
      (∀ i, U i ∈ unitaryGroup (Fin 3) ℂ) ∧ G = ∑ i, w i • (fun k => colProj (U i) k) := by
  have ht0 : 0 ≤ t := by
    have h := (Complex.nonneg_iff.mp (hpsd 0).trace_nonneg).1
    rwa [htr 0, Complex.ofReal_re] at h
  rcases ht0.lt_or_eq with ht | ht
  · -- rescale to trace one
    have hG' : (t⁻¹ • G) ∈ convexHull ℝ {(fun k => colProj U k) | U ∈ unitaryGroup (Fin 3) ℂ} := by
      refine trace_one_ternary _ (fun k => (hpsd k).smul (inv_nonneg.mpr ht.le)) (fun k => ?_) ?_
      · simp only [Pi.smul_apply, trace_smul, htr k, Complex.real_smul]
        push_cast
        field_simp
      · simp only [Pi.smul_apply, ← Finset.smul_sum, hsum, smul_smul, inv_mul_cancel₀ ht.ne',
          one_smul]
    obtain ⟨κ, _, w, z, hw0, hw1, hz, hGz⟩ := mem_convexHull_iff_exists_fintype.mp hG'
    choose U hU hUz using hz
    set e := Fintype.equivFin κ
    refine ⟨Fintype.card κ, fun i => t * w (e.symm i), U ∘ e.symm,
      fun i => mul_nonneg ht.le (hw0 _), ?_, fun i => hU _, ?_⟩
    · rw [← Finset.mul_sum, e.symm.sum_comp w, hw1, mul_one]
    · have hG : G = t • (t⁻¹ • G) := by rw [smul_smul, mul_inv_cancel₀ ht.ne', one_smul]
      rw [hG, ← hGz, Finset.smul_sum]
      rw [← e.symm.sum_comp (fun j => t • w j • z j)]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Function.comp_apply, smul_smul, ← hUz]
  · -- `t = 0`: all effects vanish
    subst ht
    refine ⟨0, Fin.elim0, Fin.elim0, fun i => i.elim0, by simp, fun i => i.elim0, ?_⟩
    funext k
    simp only [Finset.univ_eq_empty, Finset.sum_empty, Pi.zero_apply]
    exact ((hpsd k).trace_eq_zero_iff).mp (by rw [htr k]; simp)

end N22
