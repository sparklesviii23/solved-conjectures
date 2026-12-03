import Mathlib


def Conjecture : Prop := ∀ n : ℕ, 2 < n → Even n → ∃ p q, Nat.Prime p ∧ Nat.Prime q ∧ n = p + q


theorem HarnessResult : ¬ Conjecture := by
{{TACTICS}}

#print axioms HarnessResult
