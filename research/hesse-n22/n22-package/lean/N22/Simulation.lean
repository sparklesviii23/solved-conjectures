/-
N22 · Elementary facts about projective simulation.

Paper correspondence:
* `N22.sum_colProj`, `N22.trace_colProj`         — columns of a unitary give a rank-one resolution
* `N22.lbm_sum_eq_one`, `N22.lbm_posSemidef`     — labelled-basis measurements are measurements
* `N22.Sim_sum_eq_one`, `N22.Sim_posSemidef`     — Lemma `lem:compact` (every element is a measurement)
* `N22.trace_depol`, `N22.depol_depol`           — Lemma `lem:depol-algebra` items 1 and 3
* `N22.depol_mem_Sim`                            — Lemma `lem:mono`, first statement
* `N22.depol_mono_mem`, `N22.UniversalAt.mono`   — Lemma `lem:mono`, second statement
* `N22.universalAt_zero`                         — `D_0(E)` is simulable for every measurement
-/
import N22.Basic

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d : ℕ}

/-! ### Column projectors of a unitary -/

lemma colProj_apply (U : Mat d) (j r c : Fin d) :
    colProj U j r c = U r j * star (U c j) := by
  simp [colProj, vecMulVec_apply]

lemma colProj_posSemidef (U : Mat d) (j : Fin d) : (colProj U j).PosSemidef :=
  posSemidef_vecMulVec_self_star _

lemma sum_colProj {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) :
    ∑ j, colProj U j = 1 := by
  have h := mem_unitaryGroup_iff.mp hU
  ext r c
  rw [Matrix.sum_apply, ← h]
  simp [colProj_apply, Matrix.mul_apply, Matrix.star_apply]

lemma trace_colProj {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (j : Fin d) :
    (colProj U j).trace = 1 := by
  have h := mem_unitaryGroup_iff'.mp hU
  have hjj : (star U * U) j j = 1 := by rw [h, one_apply_eq]
  rw [← hjj]
  simp [colProj, trace_vecMulVec, dotProduct, Matrix.mul_apply, Matrix.star_apply, mul_comm]

/-! ### Labelled-basis measurements are measurements -/

section lbm

variable {Ω : Type*} [DecidableEq Ω]

lemma lbm_posSemidef (U : Mat d) (l : Fin d → Ω) (a : Ω) : (lbm U l a).PosSemidef := by
  unfold lbm
  induction (Finset.univ.filter fun j => l j = a) using Finset.induction_on with
  | empty => simpa using (PosSemidef.zero : (0 : Mat d).PosSemidef)
  | insert j s hj ih =>
      rw [Finset.sum_insert hj]
      exact (colProj_posSemidef U j).add ih

lemma lbm_sum_eq_one [Fintype Ω] {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (l : Fin d → Ω) :
    ∑ a, lbm U l a = 1 := by
  unfold lbm
  rw [Finset.sum_fiberwise Finset.univ l (colProj U)]
  exact sum_colProj hU

lemma trace_lbm {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ) (l : Fin d → Ω) (a : Ω) :
    (lbm U l a).trace = ((Finset.univ.filter fun j => l j = a).card : ℂ) := by
  unfold lbm
  rw [trace_sum]
  simp [trace_colProj hU]

end lbm

/-! ### Every element of `Sim` is a measurement -/

section SimMeas

variable {Ω : Type*} [Fintype Ω]

/-- The convex set of tuples of positive semidefinite matrices summing to the identity. -/
def MeasSet (d : ℕ) (Ω : Type*) [Fintype Ω] : Set (Ω → Mat d) :=
  {F | (∀ a, (F a).PosSemidef) ∧ ∑ a, F a = 1}

lemma convex_MeasSet : Convex ℝ (MeasSet d Ω) := by
  intro F hF G hG s t hs ht hst
  refine ⟨fun a => ?_, ?_⟩
  · have h1 : (s • F a).PosSemidef := (hF.1 a).smul hs
    have h2 : (t • G a).PosSemidef := (hG.1 a).smul ht
    simpa [Pi.add_apply, Pi.smul_apply] using h1.add h2
  · simp only [Pi.add_apply, Pi.smul_apply, Finset.sum_add_distrib, ← Finset.smul_sum, hF.2, hG.2]
    rw [← add_smul, hst, one_smul]

lemma LBMs_subset_MeasSet [DecidableEq Ω] : LBMs d Ω ⊆ MeasSet d Ω := by
  rintro F ⟨U, hU, l, rfl⟩
  exact ⟨lbm_posSemidef U l, lbm_sum_eq_one hU l⟩

lemma Sim_subset_MeasSet [DecidableEq Ω] : Sim d Ω ⊆ MeasSet d Ω :=
  convexHull_min LBMs_subset_MeasSet convex_MeasSet

theorem Sim_posSemidef [DecidableEq Ω] {F : Ω → Mat d} (hF : F ∈ Sim d Ω) (a : Ω) : (F a).PosSemidef :=
  (Sim_subset_MeasSet hF).1 a

theorem Sim_sum_eq_one [DecidableEq Ω] {F : Ω → Mat d} (hF : F ∈ Sim d Ω) : ∑ a, F a = 1 :=
  (Sim_subset_MeasSet hF).2

end SimMeas

/-! ### Algebra of depolarization -/

lemma trace_depol [NeZero d] (v : ℝ) (X : Mat d) : (depol d v X).trace = X.trace := by
  have hd : (d : ℂ) ≠ 0 := by exact_mod_cast (NeZero.ne d)
  simp only [depol, trace_add, trace_smul, trace_one, Fintype.card_fin, smul_eq_mul]
  push_cast
  field_simp
  ring

lemma depol_depol [NeZero d] (w v : ℝ) (X : Mat d) :
    depol d w (depol d v X) = depol d (w * v) X := by
  have hd : (d : ℂ) ≠ 0 := by exact_mod_cast (NeZero.ne d)
  rw [depol, trace_depol]
  ext i j
  simp only [depol, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, Matrix.one_apply]
  push_cast
  field_simp
  ring

/-- Depolarization as a real-linear map. -/
noncomputable def depolL (d : ℕ) (v : ℝ) : Mat d →ₗ[ℝ] Mat d where
  toFun := depol d v
  map_add' X Y := by
    ext i j
    simp only [depol, trace_add, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
    ring
  map_smul' r X := by
    ext i j
    simp only [depol, trace_smul, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul,
      RingHom.id_apply, Complex.real_smul]
    ring

/-- Depolarization applied to every effect of a tuple, as a real-linear map. -/
noncomputable def depolTuple (d : ℕ) (Ω : Type*) (v : ℝ) : (Ω → Mat d) →ₗ[ℝ] (Ω → Mat d) :=
  LinearMap.pi fun a => (depolL d v).comp (LinearMap.proj a)

@[simp] lemma depolTuple_apply (Ω : Type*) (v : ℝ) (F : Ω → Mat d) :
    depolTuple d Ω v F = fun a => depol d v (F a) := rfl

/-! ### Depolarization preserves `Sim` (Lemma `lem:mono`) -/

section mono

variable {Ω : Type*} [Fintype Ω] [DecidableEq Ω]

omit [Fintype Ω] in
/-- Averaging the label map over all cyclic shifts gives the trace-scaled identity. -/
lemma sum_shift_lbm [NeZero d] {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ)
    (l : Fin d → Ω) (a : Ω) :
    ∑ k : Fin d, lbm U (fun j => l (j + k)) a
      = ((Finset.univ.filter fun j => l j = a).card : ℂ) • (1 : Mat d) := by
  have hcount : ∀ j : Fin d,
      (∑ k : Fin d, if l (j + k) = a then (1 : ℂ) else 0)
        = ((Finset.univ.filter fun j => l j = a).card : ℂ) := by
    intro j
    have h := Equiv.sum_comp (Equiv.addLeft j) (fun m => if l m = a then (1 : ℂ) else 0)
    simp only [Equiv.coe_addLeft] at h
    refine h.trans ?_
    simp [Finset.sum_boole]
  calc ∑ k : Fin d, lbm U (fun j => l (j + k)) a
      = ∑ k : Fin d, ∑ j : Fin d, (if l (j + k) = a then (1 : ℂ) else 0) • colProj U j := by
        refine Finset.sum_congr rfl fun k _ => ?_
        unfold lbm
        rw [Finset.sum_filter]
        refine Finset.sum_congr rfl fun j _ => ?_
        split_ifs <;> simp
    _ = ∑ j : Fin d, (∑ k : Fin d, if l (j + k) = a then (1 : ℂ) else 0) • colProj U j := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [Finset.sum_smul]
    _ = ((Finset.univ.filter fun j => l j = a).card : ℂ) • (1 : Mat d) := by
        simp only [hcount]
        rw [← Finset.smul_sum, sum_colProj hU]

lemma depol_lbm_mem [NeZero d] {U : Mat d} (hU : U ∈ unitaryGroup (Fin d) ℂ)
    (l : Fin d → Ω) {t : ℝ} (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    (fun a => depol d t (lbm U l a)) ∈ Sim d Ω := by
  have hdpos : (0 : ℝ) < d := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne d)
  set avg : Ω → Mat d := ∑ k : Fin d, ((1 : ℝ) / d) • lbm U (fun j => l (j + k)) with havg
  have hmem_lbm : lbm U l ∈ Sim d Ω := subset_convexHull ℝ _ ⟨U, hU, l, rfl⟩
  have hmem_avg : avg ∈ Sim d Ω := by
    refine (convex_convexHull ℝ _).sum_mem (fun _ _ => by positivity) ?_ ?_
    · simp [Finset.card_univ, Fintype.card_fin, hdpos.ne']
    · intro k _
      exact subset_convexHull ℝ _ ⟨U, hU, fun j => l (j + k), rfl⟩
  have hcomb : t • lbm U l + (1 - t) • avg ∈ Sim d Ω :=
    convex_convexHull ℝ _ hmem_lbm hmem_avg ht0 (by linarith) (by ring)
  convert hcomb using 1
  funext a
  have hd : (d : ℂ) ≠ 0 := by exact_mod_cast (NeZero.ne d)
  have havg_a : avg a = ((1 : ℝ) / d) • (((Finset.univ.filter fun j => l j = a).card : ℂ) • (1 : Mat d)) := by
    rw [havg, Finset.sum_apply]
    simp only [Pi.smul_apply]
    rw [← Finset.smul_sum, sum_shift_lbm hU l a]
  simp only [Pi.add_apply, Pi.smul_apply, havg_a, depol, trace_lbm hU]
  ext i j
  simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, Complex.real_smul, Matrix.one_apply]
  push_cast
  field_simp
  try ring

/-- First statement of Lemma `lem:mono`: depolarization maps `Sim` into itself. -/
theorem depol_mem_Sim [NeZero d] {F : Ω → Mat d} (hF : F ∈ Sim d Ω) {t : ℝ}
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1) : (fun a => depol d t (F a)) ∈ Sim d Ω := by
  have himg : depolTuple d Ω t '' LBMs d Ω ⊆ Sim d Ω := by
    rintro _ ⟨G, ⟨U, hU, l, rfl⟩, rfl⟩
    exact depol_lbm_mem hU l ht0 ht1
  have : depolTuple d Ω t F ∈ depolTuple d Ω t '' Sim d Ω := ⟨F, hF, rfl⟩
  rw [Sim, LinearMap.image_convexHull] at this
  exact convexHull_min himg (convex_convexHull ℝ _) this

/-- Second statement of Lemma `lem:mono`: simulability at `v` implies simulability at
every `v' ∈ [0, v]`. -/
theorem depol_mono_mem [NeZero d] (E : Ω → Mat d) {v v' : ℝ}
    (h : (fun a => depol d v (E a)) ∈ Sim d Ω) (h0 : 0 ≤ v') (hv : v' ≤ v) :
    (fun a => depol d v' (E a)) ∈ Sim d Ω := by
  rcases eq_or_lt_of_le (h0.trans hv) with hv0 | hvpos
  · have : v' = 0 := le_antisymm (hv0 ▸ hv) h0
    subst this; rw [← hv0] at h; exact h
  · have ht0 : 0 ≤ v' / v := div_nonneg h0 hvpos.le
    have ht1 : v' / v ≤ 1 := (div_le_one hvpos).mpr hv
    have key := depol_mem_Sim h ht0 ht1
    have hcomp : (fun a => depol d (v' / v) (depol d v (E a))) = fun a => depol d v' (E a) := by
      funext a
      rw [depol_depol, div_mul_cancel₀ _ hvpos.ne']
    simpa [hcomp] using key

end mono

/-- Universal simulability is downward closed in the visibility. -/
theorem UniversalAt.mono [NeZero d] {v v' : ℝ} (h : UniversalAt d v) (h0 : 0 ≤ v') (hv : v' ≤ v) :
    UniversalAt d v' := by
  intro Ω _ _ E
  exact depol_mono_mem E.eff (h Ω E) h0 hv

/-! ### Visibility zero -/

/-- At visibility `0` every measurement is simulable: `D_0(E)_a = tr(E_a) I / d`. -/
theorem universalAt_zero [NeZero d] : UniversalAt d 0 := by
  intro Ω _ _ E
  have hd : (d : ℂ) ≠ 0 := by exact_mod_cast (NeZero.ne d)
  have hdR : (0 : ℝ) < d := by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne d)
  -- the weights `q a = Re(tr E_a) / d`
  set q : Ω → ℝ := fun a => (E.eff a).trace.re / d with hq
  have htr : ∀ a, (E.eff a).trace = ((E.eff a).trace.re : ℂ) := by
    intro a
    have h0 : (0 : ℂ) ≤ (E.eff a).trace := (E.psd a).trace_nonneg
    apply Complex.ext <;> simp [(Complex.nonneg_iff.mp h0).2.symm]
  have hq0 : ∀ a ∈ Finset.univ, 0 ≤ q a := by
    intro a _
    have h0 : (0 : ℂ) ≤ (E.eff a).trace := (E.psd a).trace_nonneg
    exact div_nonneg (Complex.nonneg_iff.mp h0).1 hdR.le
  have hq1 : ∑ a ∈ Finset.univ, q a = 1 := by
    have hsum : ∑ a, (E.eff a).trace = (d : ℂ) := by
      rw [← trace_sum, E.sum_eq, trace_one, Fintype.card_fin]
    have hre : ∑ a, (E.eff a).trace.re = (d : ℝ) := by
      have := congrArg Complex.re hsum
      simpa [Complex.re_sum] using this
    simp only [hq, div_eq_mul_inv, ← Finset.sum_mul, hre]
    field_simp
  have hU : (1 : Mat d) ∈ unitaryGroup (Fin d) ℂ := one_mem _
  have hmem : ∑ a ∈ Finset.univ, q a • lbm (1 : Mat d) (fun _ : Fin d => a) ∈ Sim d Ω :=
    (convex_convexHull ℝ _).sum_mem hq0 hq1
      (fun a _ => subset_convexHull ℝ _ ⟨1, hU, fun _ => a, rfl⟩)
  convert hmem using 1
  funext b
  have hconst : ∀ a : Ω, lbm (1 : Mat d) (fun _ : Fin d => a) b = if a = b then 1 else 0 := by
    intro a
    unfold lbm
    by_cases hab : a = b
    · subst hab; simp [sum_colProj hU]
    · simp [hab]
  rw [Finset.sum_apply]
  simp only [Pi.smul_apply, hconst, smul_ite, smul_zero, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  rw [depol, htr b]
  ext i j
  simp only [Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, Complex.real_smul, Matrix.one_apply, hq]
  push_cast
  field_simp
  ring

end N22
