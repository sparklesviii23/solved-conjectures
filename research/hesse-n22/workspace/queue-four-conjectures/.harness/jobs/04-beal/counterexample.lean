import Mathlib

def bealConjecture : Prop := ∀ {A B C x y z : ℕ},
    A ≠ 0 → B ≠ 0 → C ≠ 0 → 2 < x → 2 < y → 2 < z →
    A^x + B^y = C^z → 1 < Finset.gcd {A, B, C} id


def Conjecture : Prop := bealConjecture


theorem HarnessResult : ¬ Conjecture := by
{{TACTICS}}

#print axioms HarnessResult
