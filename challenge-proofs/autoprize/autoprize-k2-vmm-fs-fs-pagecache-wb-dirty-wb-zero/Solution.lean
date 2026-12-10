import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => rfl
  | succ k ih => simpa [PK2VmmFsFsPagecacheWb8FlushN] using ih

#print axioms solution
