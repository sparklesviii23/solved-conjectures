/-
N22 · Contact systems, surplus and strict failure.

Paper correspondence (n22-package/paper/sections/20-foundations.tex):
* `N22.ContactSystem`, `N22.ContactSystem.P`, `N22.ContactSystem.s`, `N22.ContactSystem.Normalized`
  — Definition `def:contact-system`
* `N22.offset`, `N22.surplus`, `N22.StrictFailure` — Definition `def:surplus` / `def:strict-failure`
* `N22.trace_pos_of_strictFailure` — Lemma `lem:zero-cost` (Step 7 of Theorem `thm:contact-reduction`)
* `N22.ContactSystem.normalize` and its lemmas — "its costs can be normalized" (Step 7)

A labelled basis `(x, ℓ)` is represented by a unitary `U` (the basis vectors `x_j` are the columns
of `U`) and a label map `ℓ : Fin d → Fin n`.
-/
import N22.Helstrom

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d n : ℕ}

/-- Definition `def:contact-system`. A contact system of size `n` in dimension `d`: unit vectors
`ψ i` with contact rays `P_i = ψ_i ψ_i*`, weights `p i > 0` with `∑ p_i P_i = I/d`, and positive
semidefinite costs `A i` with `A_i P_i = 0`. -/
structure ContactSystem (d n : ℕ) where
  /-- The unit vectors `ψ_i`. -/
  ψ : Fin n → Fin d → ℂ
  unit : ∀ i, star (ψ i) ⬝ᵥ ψ i = 1
  /-- The contact weights `p_i`. -/
  p : Fin n → ℝ
  p_pos : ∀ i, 0 < p i
  sum_eq : ∑ i, p i • vecMulVec (ψ i) (star (ψ i)) = (1 / (d : ℝ)) • (1 : Mat d)
  /-- The costs `A_i`. -/
  A : Fin n → Mat d
  A_psd : ∀ i, (A i).PosSemidef
  A_mul_P : ∀ i, A i * vecMulVec (ψ i) (star (ψ i)) = 0

namespace ContactSystem

variable (C : ContactSystem d n)

/-- The contact ray `P_i = ψ_i ψ_i*`. -/
def P (i : Fin n) : Mat d := vecMulVec (C.ψ i) (star (C.ψ i))

/-- The trace `s_i = tr A_i` of a cost. -/
noncomputable def s (i : Fin n) : ℝ := (C.A i).trace.re

/-- The costs are normalized: `∑_i p_i s_i = 1`. -/
def Normalized : Prop := ∑ i, C.p i * C.s i = 1

lemma sum_p_smul_P : ∑ i, C.p i • C.P i = (1 / (d : ℝ)) • (1 : Mat d) := C.sum_eq

lemma A_mul_P' (i : Fin n) : C.A i * C.P i = 0 := C.A_mul_P i

lemma P_isHermitian (i : Fin n) : (C.P i).IsHermitian := rankOne_isHermitian _

lemma trace_P (i : Fin n) : (C.P i).trace = 1 := by
  rw [P, trace_vecMulVec, dotProduct_comm, C.unit i]

end ContactSystem

/-- The offset `α = (1 - v)/d`. -/
noncomputable def offset (d : ℕ) (v : ℝ) : ℝ := (1 - v) / d

/-- Definition `def:surplus`. The surplus of the labelled basis given by the columns `x_j` of `U`
and the labels `ℓ : Fin d → Fin n`: `σ(x, ℓ) = ∑_j [α s_{ℓ(j)} - x_j* A_{ℓ(j)} x_j]`. -/
noncomputable def surplus (v : ℝ) (C : ContactSystem d n) (U : Mat d) (ℓ : Fin d → Fin n) : ℝ :=
  ∑ j, (offset d v * C.s (ℓ j) - (star (fun r => U r j) ⬝ᵥ (C.A (ℓ j) *ᵥ fun r => U r j)).re)

/-- Definition `def:strict-failure`. The contact system is in strict failure at visibility `v` if
every labelled basis (columns of a unitary, arbitrary labels) has negative surplus. -/
def StrictFailure (v : ℝ) (C : ContactSystem d n) : Prop :=
  ∀ U ∈ unitaryGroup (Fin d) ℂ, ∀ ℓ : Fin d → Fin n, surplus v C U ℓ < 0

/-- The surplus of the standard basis with every column labelled `i` is `-v s_i`. -/
lemma surplus_one_const [NeZero d] (v : ℝ) (C : ContactSystem d n) (i : Fin n) :
    surplus v C 1 (fun _ => i) = -v * C.s i := by
  have hd : (d : ℝ) ≠ 0 := by exact_mod_cast (NeZero.ne d)
  have hcol : ∀ j : Fin d, (fun r => (1 : Mat d) r j) = Pi.single j 1 := by
    intro j; ext r; simp [one_apply, Pi.single_apply]
  have hdiag : ∀ j, (star (fun r => (1 : Mat d) r j) ⬝ᵥ (C.A i *ᵥ fun r => (1 : Mat d) r j)).re
      = (C.A i j j).re := by
    intro j
    rw [hcol, mulVec_single_one, Pi.star_single, star_one, single_dotProduct, one_mul]
    rfl
  unfold surplus
  simp only [hdiag, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul]
  have htr : ∑ j, (C.A i j j).re = C.s i := by
    simp only [ContactSystem.s, trace, diag, Complex.re_sum]
  rw [htr, offset]
  field_simp
  ring

/-- Lemma `lem:zero-cost` (Step 7 of Theorem `thm:contact-reduction`): in strict failure at a
visibility `v > 0`, every cost trace `s_i` is positive. -/
theorem trace_pos_of_strictFailure [NeZero d] {v : ℝ} (hv : 0 < v) {C : ContactSystem d n}
    (hC : StrictFailure v C) (i : Fin n) : 0 < C.s i := by
  have h := hC 1 (one_mem _) (fun _ => i)
  rw [surplus_one_const] at h
  nlinarith

/-! ### Normalization -/

namespace ContactSystem

/-- Multiply all costs by a nonnegative number. -/
noncomputable def scale (C : ContactSystem d n) (k : ℝ) (hk : 0 ≤ k) : ContactSystem d n where
  ψ := C.ψ
  unit := C.unit
  p := C.p
  p_pos := C.p_pos
  sum_eq := C.sum_eq
  A i := k • C.A i
  A_psd i := (C.A_psd i).smul hk
  A_mul_P i := by rw [smul_mul_assoc, C.A_mul_P, smul_zero]

lemma scale_P (C : ContactSystem d n) (k : ℝ) (hk : 0 ≤ k) : (C.scale k hk).P = C.P := rfl

lemma scale_s (C : ContactSystem d n) (k : ℝ) (hk : 0 ≤ k) (i : Fin n) :
    (C.scale k hk).s i = k * C.s i := by
  simp [s, scale, trace_smul]

lemma surplus_scale (v : ℝ) (C : ContactSystem d n) (k : ℝ) (hk : 0 ≤ k) (U : Mat d)
    (ℓ : Fin d → Fin n) : surplus v (C.scale k hk) U ℓ = k * surplus v C U ℓ := by
  unfold surplus
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [scale_s]
  simp only [scale, smul_mulVec, dotProduct_smul, Complex.smul_re, smul_eq_mul]
  ring

lemma s_nonneg (C : ContactSystem d n) (i : Fin n) : 0 ≤ C.s i :=
  (Complex.nonneg_iff.mp (C.A_psd i).trace_nonneg).1

lemma sum_p_mul_s_nonneg (C : ContactSystem d n) : 0 ≤ ∑ i, C.p i * C.s i :=
  Finset.sum_nonneg fun i _ => mul_nonneg (C.p_pos i).le (C.s_nonneg i)

/-- The normalization of a contact system: all costs divided by `∑_i p_i s_i`. -/
noncomputable def normalize (C : ContactSystem d n) : ContactSystem d n :=
  C.scale (1 / ∑ i, C.p i * C.s i) (div_nonneg zero_le_one C.sum_p_mul_s_nonneg)

lemma normalize_P (C : ContactSystem d n) : C.normalize.P = C.P := rfl

lemma normalize_normalized [Nonempty (Fin n)] (C : ContactSystem d n) (hs : ∀ i, 0 < C.s i) :
    C.normalize.Normalized := by
  have hpos : 0 < ∑ i, C.p i * C.s i :=
    Finset.sum_pos (fun i _ => mul_pos (C.p_pos i) (hs i)) Finset.univ_nonempty
  unfold Normalized normalize
  simp only [scale_s]
  change ∑ i, C.p i * ((1 / ∑ i, C.p i * C.s i) * C.s i) = 1
  rw [show (∑ i, C.p i * ((1 / ∑ i, C.p i * C.s i) * C.s i))
      = (1 / ∑ i, C.p i * C.s i) * ∑ i, C.p i * C.s i by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun i _ => by ring]
  field_simp

lemma normalize_s_pos (C : ContactSystem d n) (hs : ∀ i, 0 < C.s i) [Nonempty (Fin n)]
    (i : Fin n) : 0 < C.normalize.s i := by
  have hpos : 0 < ∑ i, C.p i * C.s i :=
    Finset.sum_pos (fun i _ => mul_pos (C.p_pos i) (hs i)) Finset.univ_nonempty
  unfold normalize
  rw [scale_s]
  exact mul_pos (div_pos one_pos hpos) (hs i)

lemma strictFailure_normalize {v : ℝ} (C : ContactSystem d n) (hs : ∀ i, 0 < C.s i)
    [Nonempty (Fin n)] (hC : StrictFailure v C) : StrictFailure v C.normalize := by
  have hpos : 0 < ∑ i, C.p i * C.s i :=
    Finset.sum_pos (fun i _ => mul_pos (C.p_pos i) (hs i)) Finset.univ_nonempty
  intro U hU ℓ
  unfold normalize
  rw [surplus_scale]
  exact mul_neg_of_pos_of_neg (div_pos one_pos hpos) (hC U hU ℓ)

end ContactSystem

end N22
