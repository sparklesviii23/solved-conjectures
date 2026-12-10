import Spec
import Std

open Autoprize

private theorem residue (k d : Nat) : PK2VmmFsFsDirFsync8FlushN k d = d - k := by
  induction k generalizing d with
  | zero => rfl
  | succ k ih =>
    change PK2VmmFsFsDirFsync8FlushN k (d-1) = d-(k+1)
    rw [ih]
    omega

theorem solution : Autoprize.Statement := by
  intro n
  rw [residue, Nat.sub_self]

#print axioms solution
