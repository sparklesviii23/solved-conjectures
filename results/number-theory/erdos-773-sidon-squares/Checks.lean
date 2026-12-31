-- Modified from Tyler Holland, Erdos773 37b898e. Retuned constants for saving 10^(-89).
module

import Proof

/-!
# Independent checks on the interpretation of the theorem

These checks use only the proved interface. The proof does not import this file.
-/

namespace Verification
open IndependentPowerAudit
noncomputable section

/-- Uniqueness restricted to sorted pairs, with repetitions allowed. -/
def SortedUnique (A : Finset Nat) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ d ∈ A, a ≤ b → c ≤ d →
    a + b = c + d → a = c ∧ b = d

theorem compare_pairs (A : Finset Nat) : SortedUnique A ↔ Sidon A := by
  constructor
  · intro h a ha b hb c hc d hd hs
    rcases le_total a b with hab | hba <;> rcases le_total c d with hcd | hdc
    · exact .inl (h a ha b hb c hc d hd hab hcd hs)
    · exact .inr (h a ha b hb d hd c hc hab hdc (hs.trans (Nat.add_comm c d)))
    · exact .inr (h b hb a ha c hc d hd hba hcd ((Nat.add_comm b a).trans hs)).symm
    · exact .inl (h b hb a ha d hd c hc hba hdc
        ((Nat.add_comm b a).trans (hs.trans (Nat.add_comm c d)))).symm
  · intro h a ha b hb c hc d hd hab hcd he
    rcases h a ha b hb c hc d hd he with e | e
    · exact e
    · omega

theorem diagonal_matters : ¬ Sidon {1,25,49} := by
  intro h
  have hc := h 1 (by simp) 49 (by simp) 25 (by simp) 25 (by simp) (by decide)
  omega

theorem nonvacuous : Sidon {1,4} := by
  intro a ha b hb c hc d hd he
  simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb hc hd
  omega

open Classical in
theorem alternate_maximum (n : Nat) :
    F n = (((Finset.Icc 1 n).image (fun r : Nat => r * r)).powerset.filter
      SortedUnique).sup Finset.card := by
  unfold F squares
  simp only [pow_two, funext (fun A => propext (compare_pairs A))]

example : RootClaim := four_distinct_roots

def den : Nat := 100000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
theorem exact_delta : δ = 1/(den : Real) := by
  have e : den = 10 ^ 89 := by decide
  rw [e]
  simp only [Nat.cast_pow, Nat.cast_ofNat, δ]

theorem between : 0 < δ ∧ δ < 1 := by
  rw [exact_delta]
  have h : 1 < (den : Real) := by exact_mod_cast (show 1 < den by decide)
  exact ⟨one_div_pos.mpr (by linarith),
    (div_lt_iff₀ (by linarith : 0 < (den : Real))).mpr (by simpa using h)⟩

/-- Derive the quantified assertion without using target_exact or explicit_bound. -/
theorem alternate :
    ∃ k : Nat, ∀ n : Nat, k ≤ n → ∀ A : Finset Nat,
      (∀ a ∈ A, ∃ r : Nat, r ≠ 0 ∧ r ≤ n ∧ r * r = a) → SortedUnique A →
      (A.card : Real) < Real.rpow (n : Real) (1 - 1 / (den : Real)) := by
  classical
  obtain ⟨k,hk⟩ := Filter.eventually_atTop.mp unconditional
  refine ⟨k, fun n hn A ha hs => ?_⟩
  have hsub : A ⊆ squares n := by
    intro a h
    obtain ⟨r,h0,hr,eq⟩ := ha a h
    exact Finset.mem_image.mpr ⟨r, Finset.mem_Icc.mpr ⟨Nat.one_le_iff_ne_zero.mpr h0,hr⟩,
      (pow_two r).trans eq⟩
  have hm : A ∈ (squares n).powerset.filter Sidon :=
    Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hsub,(compare_pairs A).mp hs⟩
  have hc : A.card ≤ F n := Finset.le_sup (f := Finset.card) hm
  rw [← exact_delta]
  exact lt_of_le_of_lt (Nat.cast_le.mpr hc) (hk n hn)

set_option maxRecDepth 4096 in
theorem bound_negates : ¬(∀ e : Real, e > 0 → ∃ k : Nat, ∀ n : Nat, k ≤ n →
    Real.rpow (n:Real) (1-e) ≤ (F n : Real)) := by
  intro hyp
  obtain ⟨k,hk⟩ := hyp δ between.1
  obtain ⟨l,hl⟩ := Filter.eventually_atTop.mp unconditional
  exact (not_lt_of_ge (hk (max k l) (le_max_left _ _))) (hl _ (le_max_right _ _))

#print axioms IndependentPowerAudit.unconditional
#print axioms IndependentPowerAudit.explicit_bound
#print axioms IndependentPowerAudit.no_almost_full
#print axioms IndependentPowerAudit.four_distinct_roots
#print axioms alternate
#print axioms alternate_maximum
#print axioms bound_negates
#print axioms diagonal_matters
#print axioms nonvacuous
#check @alternate
#check @bound_negates

end
end Verification
