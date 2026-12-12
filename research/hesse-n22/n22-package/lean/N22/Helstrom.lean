/-
N22 · Optimality conditions for a fixed score (Lemma `lem:helstrom`).

Paper correspondence (n22-package/paper/sections/20-foundations.tex):
* `N22.score`               — the function `F ↦ ∑_a tr(B_a F_a)` (real part)
* `N22.hermPart`            — the Hermitian part `(Y + Y*)/2`
* `N22.exists_max_score`    — the maximum `β` is attained on the set of measurements
* `N22.helstrom_conditions` — every maximizer satisfies `H ⪰ B_a`, `(H - B_a) F_a = 0`, `tr H = β`
* `N22.helstrom_optimality` — Lemma `lem:helstrom` (both statements together)

The proof uses the perturbation `F_a = S F*_a S + t [a = b] ψψ*` with `S = I - c ψψ*` and
`t = 2c - c² |ψ|²`, and a polynomial-in-`c` argument (no derivatives).
-/
import N22.Compact

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d : ℕ} {Ω : Type*} [Fintype Ω]

/-- The score `F ↦ ∑_a Re tr(B_a F_a)` of Lemma `lem:helstrom`. -/
noncomputable def score (B F : Ω → Mat d) : ℝ :=
  ∑ a, (trace (B a * F a)).re

/-- The Hermitian part `(Y + Y*)/2` of a matrix. -/
noncomputable def hermPart (Y : Mat d) : Mat d :=
  (1 / 2 : ℝ) • (Y + Yᴴ)

omit [Fintype Ω] in
lemma hermPart_isHermitian (Y : Mat d) : (hermPart Y).IsHermitian := by
  unfold hermPart
  show ((1 / 2 : ℝ) • (Y + Yᴴ))ᴴ = (1 / 2 : ℝ) • (Y + Yᴴ)
  rw [conjTranspose_smul, conjTranspose_add, conjTranspose_conjTranspose, add_comm, star_trivial]

lemma continuous_score (B : Ω → Mat d) : Continuous (score B) := by
  unfold score
  refine continuous_finsetSum _ fun a _ => ?_
  exact Complex.continuous_re.comp (continuous_const.matrix_mul (continuous_apply a)).matrix_trace

lemma MeasSet_nonempty [Nonempty Ω] : (MeasSet d Ω).Nonempty := by
  classical
  obtain ⟨a0⟩ := ‹Nonempty Ω›
  refine ⟨fun a => if a = a0 then 1 else 0, fun a => ?_, ?_⟩
  · by_cases h : a = a0
    · simpa [h] using (PosSemidef.one : (1 : Mat d).PosSemidef)
    · simpa [h] using (PosSemidef.zero : (0 : Mat d).PosSemidef)
  · simp [Finset.sum_ite_eq']

/-- Lemma `lem:helstrom`, existence: the score attains its maximum on the set of measurements. -/
theorem exists_max_score [Nonempty Ω] (B : Ω → Mat d) :
    ∃ F ∈ MeasSet d Ω, ∀ G ∈ MeasSet d Ω, score B G ≤ score B F := by
  obtain ⟨F, hF, hmax⟩ :=
    isCompact_MeasSet.exists_isMaxOn MeasSet_nonempty (continuous_score B).continuousOn
  exact ⟨F, hF, isMaxOn_iff.mp hmax⟩

/-! ### Rank-one algebra -/

section rankOne

variable (x : Fin d → ℂ)

lemma trace_mul_rankOne (M : Mat d) :
    trace (M * vecMulVec x (star x)) = star x ⬝ᵥ (M *ᵥ x) := by
  rw [mul_vecMulVec, trace_vecMulVec, dotProduct_comm]

lemma rankOne_mul_mul_rankOne (M : Mat d) :
    vecMulVec x (star x) * M * vecMulVec x (star x)
      = (star x ⬝ᵥ (M *ᵥ x)) • vecMulVec x (star x) := by
  rw [vecMulVec_mul, vecMulVec_mul_vecMulVec, vecMulVec_smul, ← dotProduct_mulVec]

lemma rankOne_isHermitian : (vecMulVec x (star x)).IsHermitian := by
  show (vecMulVec x (star x))ᴴ = _
  rw [conjTranspose_vecMulVec, star_star]

lemma star_dotProduct_self_eq_re : star x ⬝ᵥ x = (((star x ⬝ᵥ x).re : ℝ) : ℂ) := by
  have h := dotProduct_star_self_nonneg x
  apply Complex.ext
  · simp
  · simpa using (Complex.nonneg_iff.mp h).2.symm

lemma re_star_dotProduct_self_nonneg : 0 ≤ (star x ⬝ᵥ x).re :=
  (Complex.nonneg_iff.mp (dotProduct_star_self_nonneg x)).1

end rankOne

/-- If `a > 0` and `2 c a + c² K ≤ 0` for all small `c > 0`, contradiction: the polynomial
argument of Lemma `lem:helstrom`. -/
lemma nonpos_of_forall_small {g K c₀ : ℝ} (hc₀ : 0 < c₀)
    (h : ∀ c : ℝ, 0 < c → c ≤ c₀ → 2 * c * g + c ^ 2 * K ≤ 0) : g ≤ 0 := by
  by_contra hg
  push Not at hg
  set c := min c₀ (g / (|K| + 1)) with hc
  have hK1 : 0 < |K| + 1 := by positivity
  have hcpos : 0 < c := lt_min hc₀ (div_pos hg hK1)
  have hcle : c ≤ g / (|K| + 1) := min_le_right _ _
  have hcK : c * |K| ≤ g := by
    have : c * (|K| + 1) ≤ g := by rwa [le_div_iff₀ hK1] at hcle
    nlinarith [abs_nonneg K]
  have hKabs : -|K| ≤ K := neg_abs_le K
  have := h c hcpos (min_le_left _ _)
  nlinarith [mul_le_mul_of_nonneg_left hKabs (sq_nonneg c)]

/-! ### The perturbation argument -/

section perturbation

/-- The key step of Lemma `lem:helstrom`: at a maximizer, `ψ* B_b ψ ≤ ψ* H ψ` for every vector. -/
theorem helstrom_le {B : Ω → Mat d} (hB : ∀ a, (B a).IsHermitian) {F : Ω → Mat d}
    (hF : F ∈ MeasSet d Ω) (hmax : ∀ G ∈ MeasSet d Ω, score B G ≤ score B F) (b : Ω)
    (x : Fin d → ℂ) :
    (star x ⬝ᵥ (B b *ᵥ x)).re ≤ (star x ⬝ᵥ (hermPart (∑ a, B a * F a) *ᵥ x)).re := by
  classical
  set P : Mat d := vecMulVec x (star x) with hP
  set Y : Mat d := ∑ a, B a * F a with hY
  set H : Mat d := hermPart Y with hH
  set n : ℝ := (star x ⬝ᵥ x).re with hn
  have hn0 : 0 ≤ n := re_star_dotProduct_self_nonneg x
  have hPP : P * P = n • P := by
    have := rankOne_mul_mul_rankOne x 1
    rw [mul_one, one_mulVec, star_dotProduct_self_eq_re, Complex.coe_smul] at this
    exact this
  have hPh : Pᴴ = P := rankOne_isHermitian x
  set q : Mat d → ℂ := fun M => trace (M * P) with hq
  have hqx : ∀ M, star x ⬝ᵥ (M *ᵥ x) = q M := fun M => (trace_mul_rankOne x M).symm
  rw [hqx, hqx]
  -- `q` is real-linear and `Re q(Mᴴ) = Re q(M)`
  have hq_star : ∀ M : Mat d, q Mᴴ = star (q M) := by
    intro M
    simp only [hq]
    rw [← trace_conjTranspose, conjTranspose_mul, hPh, trace_mul_comm]
  have hqH : (q H).re = (q Y).re := by
    simp only [hq, hH, hermPart, smul_mul_assoc, trace_smul, add_mul, trace_add, Complex.smul_re,
      Complex.add_re, smul_eq_mul]
    have := congrArg Complex.re (hq_star Y)
    simp only [hq, Complex.star_def, Complex.conj_re] at this
    rw [this]; ring
  have hqsum : ∀ M : Ω → Mat d, ∑ a, q (M a) = q (∑ a, M a) := by
    intro M; simp only [hq, Finset.sum_mul, trace_sum]
  have hYh : Yᴴ = ∑ a, F a * B a := by
    simp only [hY, conjTranspose_sum, conjTranspose_mul, (hF.1 _).1.eq, (hB _).eq]
  -- the quantities in the expansion
  set g : ℝ := (q (B b)).re - (q H).re with hg
  set K : ℝ := ∑ a, (q (F a) * q (B a)).re with hK
  have key : ∀ c : ℝ, 0 < c → c ≤ 1 / (n + 1) →
      2 * c * g + c ^ 2 * (K - n * (q (B b)).re) ≤ 0 := by
    intro c hc0 hc1
    have hcn : c * n ≤ 1 := by
      rw [le_div_iff₀ (by linarith)] at hc1; nlinarith
    set t : ℝ := 2 * c - c ^ 2 * n with ht
    have ht0 : 0 ≤ t := by nlinarith
    set S : Mat d := 1 - c • P with hS
    have hSh : Sᴴ = S := by
      rw [hS, conjTranspose_sub, conjTranspose_one, conjTranspose_smul, hPh, star_trivial]
    have hSS : S * S = 1 - t • P := by
      rw [hS]
      simp only [sub_mul, mul_sub, one_mul, mul_one, smul_mul_assoc, mul_smul_comm, hPP]
      rw [ht]
      module
    let G : Ω → Mat d := fun a => S * F a * S + if a = b then t • P else 0
    have hG : G ∈ MeasSet d Ω := by
      refine ⟨fun a => ?_, ?_⟩
      · have h1 : (S * F a * S).PosSemidef := by
          have := (hF.1 a).conjTranspose_mul_mul_same S
          rwa [hSh] at this
        have h2 : (if a = b then t • P else 0).PosSemidef := by
          split_ifs
          · exact (posSemidef_vecMulVec_self_star x).smul ht0
          · exact PosSemidef.zero
        exact h1.add h2
      · simp only [G, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
        rw [← Finset.sum_mul, ← Finset.mul_sum, hF.2, mul_one, hSS, sub_add_cancel]
    have hexp : ∀ a, (trace (B a * G a)).re = (trace (B a * F a)).re
        - c * (q (F a * B a)).re - c * (q (B a * F a)).re + c ^ 2 * (q (F a) * q (B a)).re
        + (if a = b then t * (q (B b)).re else 0) := by
      intro a
      have hSFS : S * F a * S = F a - c • (P * F a) - c • (F a * P)
          + (c ^ 2 : ℝ) • (P * F a * P) := by
        rw [hS]
        simp only [sub_mul, mul_sub, one_mul, mul_one, smul_mul_assoc, mul_smul_comm]
        module
      have hPFP : P * F a * P = q (F a) • P := by
        rw [hP, rankOne_mul_mul_rankOne, hqx]
      simp only [G, mul_add, trace_add, Complex.add_re, hSFS, hPFP]
      simp only [mul_sub, trace_sub, mul_smul_comm, trace_smul, Complex.sub_re, Complex.smul_re,
        smul_eq_mul]
      have h1 : trace (B a * (P * F a)) = q (F a * B a) := by
        simp only [hq]; rw [← mul_assoc, trace_mul_cycle]
      have h2 : trace (B a * (F a * P)) = q (B a * F a) := by
        simp only [hq]; rw [← mul_assoc]
      have h3 : trace (B a * P) = q (B a) := rfl
      rw [h1, h2, h3]
      congr 1
      split_ifs with hab
      · subst hab
        rw [mul_smul_comm, trace_smul, Complex.smul_re, h3, smul_eq_mul]
      · simp
    have hscore : score B G = score B F + (2 * c * g + c ^ 2 * (K - n * (q (B b)).re)) := by
      simp only [score, hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
        Finset.sum_ite_eq', Finset.mem_univ, ite_true]
      have hsumFB : ∑ a, (q (F a * B a)).re = (q Y).re := by
        rw [← Complex.re_sum, hqsum, ← hYh, hq_star, Complex.star_def, Complex.conj_re]
      have hsumBF : ∑ a, (q (B a * F a)).re = (q Y).re := by
        rw [← Complex.re_sum, hqsum]
      rw [hsumFB, hsumBF, hg, hK, ← hqH, ht]
      ring
    have := hmax G hG
    linarith
  have := nonpos_of_forall_small (c₀ := 1 / (n + 1)) (by positivity) key
  linarith

end perturbation

/-! ### Traces of products of positive semidefinite matrices -/

section traceProduct

open scoped MatrixOrder

omit [Fintype Ω] in
lemma exists_eq_conjTranspose_mul_self {A : Mat d} (hA : A.PosSemidef) : ∃ C : Mat d, A = Cᴴ * C :=
  CStarAlgebra.nonneg_iff_eq_star_mul_self.mp hA.nonneg

omit [Fintype Ω] in
/-- The trace of a product of two positive semidefinite matrices is nonnegative. -/
lemma re_trace_mul_nonneg {A F : Mat d} (hA : A.PosSemidef) (hF : F.PosSemidef) :
    0 ≤ (trace (A * F)).re := by
  obtain ⟨C, rfl⟩ := exists_eq_conjTranspose_mul_self hF
  rw [← mul_assoc, trace_mul_cycle]
  exact (Complex.nonneg_iff.mp (hA.mul_mul_conjTranspose_same C).trace_nonneg).1

omit [Fintype Ω] in
/-- If the trace of a product of two positive semidefinite matrices vanishes, the product is
zero. -/
lemma mul_eq_zero_of_re_trace_mul_eq_zero {A F : Mat d} (hA : A.PosSemidef) (hF : F.PosSemidef)
    (h : (trace (A * F)).re = 0) : A * F = 0 := by
  obtain ⟨C, rfl⟩ := exists_eq_conjTranspose_mul_self hF
  obtain ⟨D, rfl⟩ := exists_eq_conjTranspose_mul_self hA
  have hM : (D * Cᴴ)ᴴ * (D * Cᴴ) = C * (Dᴴ * D) * Cᴴ := by
    rw [conjTranspose_mul, conjTranspose_conjTranspose]; simp only [mul_assoc]
  have htr : trace ((D * Cᴴ)ᴴ * (D * Cᴴ)) = trace (Dᴴ * D * (Cᴴ * C)) := by
    rw [hM, trace_mul_cycle, trace_mul_comm]
  have hpsd : ((D * Cᴴ)ᴴ * (D * Cᴴ)).PosSemidef := posSemidef_conjTranspose_mul_self _
  have h0 : trace ((D * Cᴴ)ᴴ * (D * Cᴴ)) = 0 := by
    have hnn := Complex.nonneg_iff.mp hpsd.trace_nonneg
    apply Complex.ext
    · rw [htr, h]; rfl
    · rw [← hnn.2]; rfl
  have hDC : D * Cᴴ = 0 := trace_conjTranspose_mul_self_eq_zero_iff.mp h0
  calc Dᴴ * D * (Cᴴ * C) = Dᴴ * (D * Cᴴ) * C := by simp only [mul_assoc]
    _ = 0 := by rw [hDC, mul_zero, zero_mul]

end traceProduct

/-! ### Lemma `lem:helstrom` -/

lemma trace_hermPart (Y : Mat d) : (hermPart Y).trace = ((Y.trace.re : ℝ) : ℂ) := by
  unfold hermPart
  rw [trace_smul, trace_add, trace_conjTranspose]
  apply Complex.ext
  · simp only [Complex.smul_re, Complex.add_re, Complex.star_def, Complex.conj_re, smul_eq_mul,
      Complex.ofReal_re]; ring
  · simp only [Complex.smul_im, Complex.add_im, Complex.star_def, Complex.conj_im, smul_eq_mul,
      Complex.ofReal_im]; ring

/-- Lemma `lem:helstrom`, optimality conditions: if `F` maximizes the score over measurements and
`H` is the Hermitian part of `∑_a B_a F_a`, then `H ⪰ B_a`, `(H - B_a) F_a = 0` and `tr H = β`. -/
theorem helstrom_conditions {B : Ω → Mat d} (hB : ∀ a, (B a).IsHermitian) {F : Ω → Mat d}
    (hF : F ∈ MeasSet d Ω) (hmax : ∀ G ∈ MeasSet d Ω, score B G ≤ score B F) :
    (∀ a, (hermPart (∑ a, B a * F a) - B a).PosSemidef) ∧
    (∀ a, (hermPart (∑ a, B a * F a) - B a) * F a = 0) ∧
    (hermPart (∑ a, B a * F a)).trace = (score B F : ℂ) := by
  set H := hermPart (∑ a, B a * F a) with hH
  have hHh : H.IsHermitian := hermPart_isHermitian _
  have htr : H.trace = (score B F : ℂ) := by
    rw [hH, trace_hermPart, trace_sum, Complex.re_sum]; rfl
  have hpsd : ∀ a, (H - B a).PosSemidef := by
    intro a
    refine PosSemidef.of_dotProduct_mulVec_nonneg (hHh.sub (hB a)) fun x => ?_
    rw [Complex.nonneg_iff]
    constructor
    · rw [sub_mulVec, dotProduct_sub, Complex.sub_re, sub_nonneg]
      exact helstrom_le hB hF hmax a x
    · have := (hHh.sub (hB a)).im_star_dotProduct_mulVec_self x
      simpa using this.symm
  refine ⟨hpsd, fun a => ?_, htr⟩
  -- complementary slackness
  have hsum : ∑ a, (trace ((H - B a) * F a)).re = 0 := by
    have h1 : ∑ a, trace ((H - B a) * F a) = H.trace - (score B F : ℂ) := by
      simp only [sub_mul, trace_sub, Finset.sum_sub_distrib, ← trace_sum, ← Finset.mul_sum, hF.2,
        mul_one]
      congr 1
      apply Complex.ext
      · simp [score, Complex.re_sum]
      · simp only [trace_sum, Complex.im_sum, Complex.ofReal_im]
        refine Finset.sum_eq_zero fun a _ => ?_
        -- `tr(B_a F_a)` is real for Hermitian `B_a`, `F_a`
        have hreal : star (trace (B a * F a)) = trace (B a * F a) := by
          rw [← trace_conjTranspose, conjTranspose_mul, (hB a).eq, (hF.1 a).1.eq, trace_mul_comm]
        have := congrArg Complex.im hreal
        simp only [Complex.star_def, Complex.conj_im] at this
        linarith
    rw [← Complex.re_sum, h1, htr, sub_self, Complex.zero_re]
  have hnn : ∀ b, 0 ≤ (trace ((H - B b) * F b)).re := fun b => re_trace_mul_nonneg (hpsd b) (hF.1 b)
  have h0 : (trace ((H - B a) * F a)).re = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg fun b _ => hnn b).mp hsum a (Finset.mem_univ a)
  exact mul_eq_zero_of_re_trace_mul_eq_zero (hpsd a) (hF.1 a) h0

/-- **Lemma `lem:helstrom`** (optimality conditions). Let `B : Ω → Mat d` be Hermitian, with `Ω`
finite and nonempty. The score `F ↦ ∑_a Re tr(B_a F_a)` attains its maximum on the set of
measurements, and for every maximizer `F` the Hermitian part `H` of `∑_a B_a F_a` satisfies
`H - B_a ⪰ 0`, `(H - B_a) F_a = 0` for all `a`, and `tr H` equals the maximum. -/
theorem helstrom_optimality [Nonempty Ω] {B : Ω → Mat d} (hB : ∀ a, (B a).IsHermitian) :
    (∃ F ∈ MeasSet d Ω, ∀ G ∈ MeasSet d Ω, score B G ≤ score B F) ∧
    ∀ F ∈ MeasSet d Ω, (∀ G ∈ MeasSet d Ω, score B G ≤ score B F) →
      (∀ a, (hermPart (∑ a, B a * F a) - B a).PosSemidef) ∧
      (∀ a, (hermPart (∑ a, B a * F a) - B a) * F a = 0) ∧
      (hermPart (∑ a, B a * F a)).trace = (score B F : ℂ) :=
  ⟨exists_max_score B, fun _ hF hmax => helstrom_conditions hB hF hmax⟩

end N22
