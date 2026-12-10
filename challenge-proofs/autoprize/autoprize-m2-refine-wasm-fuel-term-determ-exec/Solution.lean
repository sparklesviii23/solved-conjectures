import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s t i j hs hi
  subst t
  subst j
  exact ⟨rfl, Nat.mod_lt _ (by decide : 0 < 10000)⟩

#print axioms solution
