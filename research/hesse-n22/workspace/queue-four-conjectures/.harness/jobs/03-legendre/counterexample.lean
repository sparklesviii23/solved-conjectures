import Mathlib


def Conjecture : Prop := ∀ n ≥ 1, ∃ p ∈ Set.Ioo (n ^ 2) ((n + 1) ^ 2), Nat.Prime p


theorem HarnessResult : ¬ Conjecture := by
{{TACTICS}}

#print axioms HarnessResult
