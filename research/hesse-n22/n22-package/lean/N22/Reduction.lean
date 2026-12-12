/-
N22 · The contact reduction (Theorem `thm:contact-reduction`, Corollary `cor:sufficient`).

Paper correspondence (n22-package/paper/sections/20-foundations.tex):
* `N22.exists_cost_tuple`               — Steps 1–3 (separation, optimal measurement, witness shift)
* `N22.exists_contactSystem_of_costs`   — Steps 4–7 (spectral splitting, Carathéodory, contact system)
* `N22.contact_reduction`               — Theorem `thm:contact-reduction`
* `N22.contact_reduction_normalized`    — Theorem `thm:contact-reduction`, with normalized costs
* `N22.universalAt_of_no_strictFailure` — Corollary `cor:sufficient` (positive-trace form)
* `N22.universalAt_of_normalized`       — Corollary `cor:sufficient` (as stated in the paper)
-/
import N22.ReductionLemmas

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d : ℕ}

/-- The sum of `tr(W_a Π_a)` over a labelled-basis measurement, column by column. -/
lemma sum_trace_mul_lbm {Ω : Type*} [Fintype Ω] [DecidableEq Ω] (W : Ω → Mat d) (U : Mat d)
    (ℓ : Fin d → Ω) :
    ∑ a, trace (W a * lbm U ℓ a) = ∑ j, trace (W (ℓ j) * colProj U j) := by
  unfold lbm
  simp only [Finset.mul_sum, trace_sum]
  rw [← Finset.sum_fiberwise Finset.univ ℓ (fun j => trace (W (ℓ j) * colProj U j))]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun j hj => ?_
  rw [(Finset.mem_filter.mp hj).2]

/-- Steps 1–3 of Theorem `thm:contact-reduction`: a failure of simulation gives a measurement `F*`
and positive semidefinite costs `A_a` with `A_a F*_a = 0` such that every labelled basis with labels
in `Ω` has negative surplus (inequality (R1)). -/
theorem exists_cost_tuple [NeZero d] {v : ℝ} (hv0 : 0 < v) {Ω : Type*} [Fintype Ω] [DecidableEq Ω]
    (E : Measurement d Ω) (hE : (fun a => depol d v (E.eff a)) ∉ Sim d Ω) :
    ∃ Fs A : Ω → Mat d, Fs ∈ MeasSet d Ω ∧ (∀ a, (A a).PosSemidef) ∧ (∀ a, A a * Fs a = 0) ∧
      ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ ℓ : Fin d → Ω,
        ∑ j, (offset d v * (A (ℓ j)).trace.re
          - (star (fun r => U r j) ⬝ᵥ (A (ℓ j) *ᵥ fun r => U r j)).re) < 0 := by
  have hdR : (d : ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne d)
  -- Step 1: separation
  obtain ⟨f, u, hfS, hfE⟩ :=
    geometric_hahn_banach_closed_point (convex_Sim (d := d) (Ω := Ω)) isClosed_Sim hE
  obtain ⟨W, hWh, hW⟩ := exists_herm_witness (f : (Ω → Mat d) →ₗ[ℝ] ℝ)
  simp only [ContinuousLinearMap.coe_coe] at hW
  -- Step 2: optimal measurement
  have hne : Nonempty Ω := by
    by_contra h
    rw [not_nonempty_iff] at h
    have h1 := congrFun (congrFun E.sum_eq 0) 0
    simp [Finset.univ_eq_empty] at h1
  set B : Ω → Mat d := fun a => depol d v (W a) with hB
  have hBh : ∀ a, (B a).IsHermitian := fun a => isHermitian_depol v (hWh a)
  obtain ⟨Fs, hFs, hmax⟩ := exists_max_score B
  obtain ⟨hpsd, hzero, -⟩ := helstrom_conditions hBh hFs hmax
  set H := hermPart (∑ a, B a * Fs a) with hH
  refine ⟨Fs, fun a => H - B a, hFs, hpsd, hzero, ?_⟩
  -- Step 3: the witness at `D_v(E)` is at most `tr H`
  have hEval : f (fun a => depol d v (E.eff a)) ≤ (H.trace).re := by
    rw [hW _ fun a => isHermitian_depol v (E.psd a).1]
    have h1 : ∀ a, (trace (W a * depol d v (E.eff a))).re
        = (trace (H * E.eff a)).re - (trace ((H - B a) * E.eff a)).re := by
      intro a
      rw [trace_mul_depol, sub_mul, trace_sub, Complex.sub_re]
      ring
    simp only [h1, Finset.sum_sub_distrib]
    have h2 : ∑ a, (trace (H * E.eff a)).re = (H.trace).re := by
      rw [← Complex.re_sum, ← trace_sum, ← Finset.mul_sum, E.sum_eq, mul_one]
    rw [h2, sub_le_self_iff]
    exact Finset.sum_nonneg fun a _ => re_trace_mul_nonneg (hpsd a) (E.psd a)
  intro U hU ℓ
  have hmem : lbm U ℓ ∈ Sim d Ω := subset_convexHull ℝ _ ⟨U, hU, ℓ, rfl⟩
  have hlt := hfS _ hmem
  -- the witness at a labelled basis
  have hlbm : v * f (lbm U ℓ) = v * (H.trace).re + ∑ j, (offset d v * ((H - B (ℓ j)).trace).re
      - (star (fun r => U r j) ⬝ᵥ ((H - B (ℓ j)) *ᵥ fun r => U r j)).re) := by
    rw [hW _ fun a => (lbm_posSemidef U ℓ a).1, ← Complex.re_sum, sum_trace_mul_lbm,
      Complex.re_sum, Finset.mul_sum]
    have h1 : ∀ j, v * (trace (W (ℓ j) * colProj U j)).re
        = (trace (H * colProj U j)).re - offset d v * (H.trace).re
          + (offset d v * ((H - B (ℓ j)).trace).re
            - (star (fun r => U r j) ⬝ᵥ ((H - B (ℓ j)) *ᵥ fun r => U r j)).re) := by
      intro j
      rw [mul_re_trace_eq v _ _ (trace_colProj hU j)]
      have hq : star (fun r => U r j) ⬝ᵥ ((H - B (ℓ j)) *ᵥ fun r => U r j)
          = trace ((H - B (ℓ j)) * colProj U j) := (trace_mul_rankOne _ _).symm
      rw [hq]
      simp only [sub_mul, trace_sub, Complex.sub_re, B]
      ring
    simp only [h1, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have h2 : ∑ j, (trace (H * colProj U j)).re = (H.trace).re := by
      rw [← Complex.re_sum, ← trace_sum, ← Finset.mul_sum, sum_colProj hU, mul_one]
    rw [h2, offset]
    field_simp
    ring
  have hfinal : ∑ j, (offset d v * ((H - B (ℓ j)).trace).re
      - (star (fun r => U r j) ⬝ᵥ ((H - B (ℓ j)) *ᵥ fun r => U r j)).re) < 0 := by
    have : f (lbm U ℓ) < (H.trace).re := by linarith
    have := mul_lt_mul_of_pos_left this hv0
    linarith
  exact hfinal

/-- Steps 4–7 of Theorem `thm:contact-reduction`: from the cost tuple of `exists_cost_tuple`,
spectral splitting and Carathéodory's theorem produce a contact system of size at most `d²` in
strict failure, with linearly independent rays and positive traces. -/
theorem exists_contactSystem_of_costs [NeZero d] {v : ℝ} (hv0 : 0 < v) {Ω : Type*} [Fintype Ω]
    [DecidableEq Ω] {Fs A : Ω → Mat d} (hFs : Fs ∈ MeasSet d Ω) (hA : ∀ a, (A a).PosSemidef)
    (hAF : ∀ a, A a * Fs a = 0)
    (hfail : ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ ℓ : Fin d → Ω,
      ∑ j, (offset d v * (A (ℓ j)).trace.re
        - (star (fun r => U r j) ⬝ᵥ (A (ℓ j) *ᵥ fun r => U r j)).re) < 0) :
    ∃ n ≤ d ^ 2, ∃ C : ContactSystem d n,
      StrictFailure v C ∧ (∀ i, 0 < (C.A i).trace.re) ∧ LinearIndependent ℝ C.P := by
  have hdpos : (0 : ℝ) < d := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne d)
  -- Step 4: spectral splitting
  have hFh : ∀ a, (Fs a).IsHermitian := fun a => (hFs.1 a).1
  let U : Ω → Mat d := fun a => ((hFh a).eigenvectorUnitary : Mat d)
  have hU : ∀ a, U a ∈ unitaryGroup (Fin d) ℂ := fun a => ((hFh a).eigenvectorUnitary).2
  let lam : Ω × Fin d → ℝ := fun r => (hFh r.1).eigenvalues r.2
  let Q : Ω × Fin d → Mat d := fun r => colProj (U r.1) r.2
  have hlam0 : ∀ r, 0 ≤ lam r := fun r => (hFs.1 r.1).eigenvalues_nonneg r.2
  have hsumQ : ∑ r, lam r • Q r = 1 := by
    rw [Fintype.sum_prod_type, ← hFs.2]
    exact Finset.sum_congr rfl fun a _ => (eq_sum_eigenvalues_smul_colProj (hFh a)).symm
  have htrQ : ∀ r, (Q r).trace = 1 := fun r => trace_colProj (hU r.1) r.2
  have hsumlam : ∑ r, lam r = d := by
    have := congrArg (fun X : Mat d => (X.trace).re) hsumQ
    simpa [trace_sum, trace_smul, htrQ, Complex.re_sum] using this
  have hAQ : ∀ r, lam r ≠ 0 → A r.1 * Q r = 0 := fun r hr =>
    mul_colProj_eq_zero (hFh r.1) (hAF r.1) r.2 hr
  -- Step 5: vertex selection
  let S : Set (Mat d) := {X | ∃ r, 0 < lam r ∧ X = Q r}
  have hmem : (1 / (d : ℝ)) • (1 : Mat d) ∈ convexHull ℝ S := by
    let t := Finset.univ.filter (fun r => 0 < lam r)
    have hzero : ∀ r, r ∉ t → lam r = 0 := by
      intro r hr
      have : ¬ 0 < lam r := by simpa [t] using hr
      exact le_antisymm (not_lt.mp this) (hlam0 r)
    have h1 : ∑ r ∈ t, (lam r / d) • Q r = (1 / (d : ℝ)) • (1 : Mat d) := by
      rw [Finset.sum_subset (Finset.subset_univ t) (fun r _ hr => by rw [hzero r hr]; simp),
        ← hsumQ, Finset.smul_sum]
      refine Finset.sum_congr rfl fun r _ => ?_
      rw [smul_smul]; congr 1; ring
    have h2 : ∑ r ∈ t, lam r / d = 1 := by
      rw [Finset.sum_subset (Finset.subset_univ t) (fun r _ hr => by rw [hzero r hr]; simp),
        ← Finset.sum_div, hsumlam, div_self hdpos.ne']
    rw [← h1]
    exact (convex_convexHull ℝ S).sum_mem (fun r _ => div_nonneg (hlam0 r) hdpos.le) h2
      (fun r hr => subset_convexHull ℝ S ⟨r, (Finset.mem_filter.mp hr).2, rfl⟩)
  obtain ⟨ι, _, z, w, hzS, hai, hw0, hw1, hzw⟩ := eq_pos_convex_span_of_mem_convexHull hmem
  have hz : ∀ i, ∃ r, 0 < lam r ∧ z i = Q r := fun i => hzS ⟨i, rfl⟩
  choose rr hrr hzr using hz
  let eqv := Fintype.equivFin ι
  -- Step 6: the contact system
  let C : ContactSystem d (Fintype.card ι) :=
    { ψ := fun i => fun row => U (rr (eqv.symm i)).1 row (rr (eqv.symm i)).2
      unit := fun i => colProj_unit (hU _) _
      p := fun i => w (eqv.symm i)
      p_pos := fun i => hw0 _
      sum_eq := by
        rw [← hzw, ← Equiv.sum_comp eqv.symm (fun i => w i • z i)]
        exact Finset.sum_congr rfl fun i _ => by rw [hzr]; rfl
      A := fun i => A (rr (eqv.symm i)).1
      A_psd := fun i => hA _
      A_mul_P := fun i => hAQ _ (hrr _).ne' }
  have hP : ∀ i, C.P i = z (eqv.symm i) := fun i => (hzr _).symm
  have hfailC : StrictFailure v C := fun U' hU' ℓ =>
    hfail U' hU' (fun j => (rr (eqv.symm (ℓ j))).1)
  have hli : LinearIndependent ℝ C.P := by
    have h1 : LinearIndependent ℝ z :=
      linearIndependent_of_affineIndependent hai (fun i => by rw [hzr]; exact htrQ _)
    have h2 := h1.comp eqv.symm eqv.symm.injective
    convert h2 using 1
    funext i
    exact hP i
  -- Step 7: positive traces
  exact ⟨Fintype.card ι, card_le_sq_of_linearIndependent hli (fun i => C.P_isHermitian i), C,
    hfailC, trace_pos_of_strictFailure hv0 hfailC, hli⟩

/-- **Theorem `thm:contact-reduction`** (contact reduction). Let `d ≥ 1`, `0 < v ≤ 1`, and let `E`
be a measurement with finite outcome set `Ω` such that `D_v(E) ∉ Sim_d(Ω)`. Then there is a
contact system of size `n ≤ d²` in strict failure at visibility `v`, whose cost traces are positive
and whose contact rays are linearly independent over `ℝ`. (The hypothesis `v ≤ 1` of the paper is
kept in the statement; the proof does not use it.) -/
theorem contact_reduction [NeZero d] {v : ℝ} (hv0 : 0 < v) (_hv1 : v ≤ 1) {Ω : Type*} [Fintype Ω]
    [DecidableEq Ω] (E : Measurement d Ω) (hE : (fun a => depol d v (E.eff a)) ∉ Sim d Ω) :
    ∃ n ≤ d ^ 2, ∃ C : ContactSystem d n,
      StrictFailure v C ∧ (∀ i, 0 < (C.A i).trace.re) ∧ LinearIndependent ℝ C.P := by
  obtain ⟨Fs, A, hFs, hA, hAF, hfail⟩ := exists_cost_tuple hv0 E hE
  exact exists_contactSystem_of_costs hv0 hFs hA hAF hfail

/-- A contact system in positive dimension has at least one contact. -/
lemma ContactSystem.pos_size [NeZero d] {n : ℕ} (C : ContactSystem d n) : 0 < n := by
  rcases Nat.eq_zero_or_pos n with rfl | h
  · exfalso
    have h1 := congrFun (congrFun C.sum_eq 0) 0
    simp at h1
    exact (NeZero.ne d) (by exact_mod_cast h1.symm)
  · exact h

/-- **Theorem `thm:contact-reduction`**, normalized form: the contact system can moreover be
chosen with normalized costs `∑_i p_i s_i = 1`. -/
theorem contact_reduction_normalized [NeZero d] {v : ℝ} (hv0 : 0 < v) (hv1 : v ≤ 1) {Ω : Type*}
    [Fintype Ω] [DecidableEq Ω] (E : Measurement d Ω)
    (hE : (fun a => depol d v (E.eff a)) ∉ Sim d Ω) :
    ∃ n ≤ d ^ 2, ∃ C : ContactSystem d n,
      StrictFailure v C ∧ (∀ i, 0 < (C.A i).trace.re) ∧ LinearIndependent ℝ C.P ∧
        C.Normalized := by
  obtain ⟨n, hn, C, hC, hs, hli⟩ := contact_reduction hv0 hv1 E hE
  have : Nonempty (Fin n) := ⟨⟨0, C.pos_size⟩⟩
  exact ⟨n, hn, C.normalize, C.strictFailure_normalize hs hC, C.normalize_s_pos hs, hli,
    C.normalize_normalized hs⟩

/-- **Corollary `cor:sufficient`** (positive-trace form). If every contact system of size at most
`d²` with positive cost traces and linearly independent rays has a labelled basis with nonnegative
surplus at visibility `v ∈ (0, 1]`, then `D_v(E)` is projectively simulable for every finite
measurement `E`, that is, `v_d ≥ v`. -/
theorem universalAt_of_no_strictFailure [NeZero d] {v : ℝ} (hv0 : 0 < v) (hv1 : v ≤ 1)
    (h : ∀ n ≤ d ^ 2, ∀ C : ContactSystem d n, (∀ i, 0 < (C.A i).trace.re) →
      LinearIndependent ℝ C.P →
        ∃ U ∈ unitaryGroup (Fin d) ℂ, ∃ ℓ : Fin d → Fin n, 0 ≤ surplus v C U ℓ) :
    UniversalAt d v := by
  intro Ω _ _ E
  by_contra hE
  obtain ⟨n, hn, C, hC, hs, hli⟩ := contact_reduction hv0 hv1 E hE
  obtain ⟨U, hU, ℓ, hsur⟩ := h n hn C hs hli
  exact absurd (hC U hU ℓ) (not_lt.mpr hsur)

/-- **Corollary `cor:sufficient`** (as stated in the paper). Let `0 < v ≤ 1`. If every contact
system of size at most `d²` with linearly independent rays and normalized costs has a labelled basis
with nonnegative surplus, then `D_v(E) ∈ Sim_d(Ω)` for every finite measurement `E`, that is,
`v_d ≥ v`. -/
theorem universalAt_of_normalized [NeZero d] {v : ℝ} (hv0 : 0 < v) (hv1 : v ≤ 1)
    (h : ∀ n ≤ d ^ 2, ∀ C : ContactSystem d n, LinearIndependent ℝ C.P → C.Normalized →
      ∃ U ∈ unitaryGroup (Fin d) ℂ, ∃ ℓ : Fin d → Fin n, 0 ≤ surplus v C U ℓ) :
    UniversalAt d v := by
  intro Ω _ _ E
  by_contra hE
  obtain ⟨n, hn, C, hC, -, hli, hnorm⟩ := contact_reduction_normalized hv0 hv1 E hE
  obtain ⟨U, hU, ℓ, hsur⟩ := h n hn C hli hnorm
  exact absurd (hC U hU ℓ) (not_lt.mpr hsur)

end N22
