import Mathlib

def HasSierpinskiDecomposition (n : ℕ) : Prop :=
  ∃ x y z : ℕ, 1 ≤ x ∧ 1 ≤ y ∧ 1 ≤ z ∧
    (5 : ℚ) / (n : ℚ) = 1 / (x : ℚ) + 1 / (y : ℚ) + 1 / (z : ℚ)


def Conjecture : Prop := ∀ {n : ℕ}, 2 ≤ n → HasSierpinskiDecomposition n


theorem HarnessResult : ¬ Conjecture := by
{{TACTICS}}

#print axioms HarnessResult
