import Spec
import Std

open Autoprize
private theorem exactFlush (k d : Nat) :
    PK2VmmFsFsAtomicRename8FlushN k d = d - k := by
  induction k generalizing d with
  | zero => simp [PK2VmmFsFsAtomicRename8FlushN]
  | succ k ih =>
    change PK2VmmFsFsAtomicRename8FlushN k (d - 1) = d - (k+1)
    rw [ih]
    omega

theorem solution : Autoprize.Statement := by
  intro n
  rw [exactFlush]
  exact Nat.sub_self n

#print axioms solution
