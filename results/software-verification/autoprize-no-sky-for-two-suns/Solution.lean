import Spec
import Std

open Autoprize

private theorem oneBelow (n a b : Nat) (h : a+b ≤ n) :
    2*a ≤ n ∨ 2*b ≤ n := by omega

theorem solution : Autoprize.Statement := by
  intro n a b h both
  obtain ⟨ha,hb⟩ := both
  rcases oneBelow n a b h with h | h <;> omega

#print axioms solution
