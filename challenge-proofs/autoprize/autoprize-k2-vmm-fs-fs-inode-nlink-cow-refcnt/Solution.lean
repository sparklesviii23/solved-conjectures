import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r hr
  simp [PK2VmmFsFsInodeNlink3DecRef, Nat.not_le_of_lt hr]
  omega

#print axioms solution
