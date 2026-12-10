import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro rc h
  have hn : ¬rc ≤ 1 := Nat.not_le_of_gt h
  simp [PK2VmmFsFsAtomicRename3DecRef, hn]
  omega

#print axioms solution
