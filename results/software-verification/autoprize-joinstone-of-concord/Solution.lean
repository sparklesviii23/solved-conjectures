import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c
  exact ⟨Nat.max_assoc a b c, Nat.max_self a⟩

#print axioms solution
