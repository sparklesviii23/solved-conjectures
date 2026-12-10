import Spec
import Std

open Autoprize

private theorem freedExactly (n : Nat) : (PK2VmmFsFsDirFsync3DecRef n).2 = true ↔ n ≤ 1 := by
  unfold PK2VmmFsFsDirFsync3DecRef
  split <;> simp_all

theorem solution : Autoprize.Statement := by
  intro rc h
  have hn : ¬ rc ≤ 1 := Nat.not_le_of_gt h
  simp [PK2VmmFsFsDirFsync3DecRef, hn]
  omega

#print axioms solution
