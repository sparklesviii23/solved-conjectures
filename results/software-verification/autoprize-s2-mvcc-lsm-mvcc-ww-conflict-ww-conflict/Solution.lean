import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b hab
  simp [PMvccWwConflict1CanCommit, Nat.not_le_of_lt hab]

#print axioms solution
