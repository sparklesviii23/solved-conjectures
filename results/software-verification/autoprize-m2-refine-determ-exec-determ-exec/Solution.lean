import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  rintro s _ i _ rfl rfl
  exact ⟨rfl, Nat.mod_lt _ (by decide)⟩

#print axioms solution
