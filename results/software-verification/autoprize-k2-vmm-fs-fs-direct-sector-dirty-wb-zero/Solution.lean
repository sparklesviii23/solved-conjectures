import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => simpa only [PK2VmmFsFsDirectSector8FlushN, Nat.add_one_sub_one] using ih

#print axioms solution
