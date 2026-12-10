import Spec
import Std

open Autoprize

private theorem exactSeal (l f a q : Nat) :
    PZ1ClosureFullRaftFence3AckOk l f a q = true ↔ l ≤ f ∧ q ≤ a := by
  simp [PZ1ClosureFullRaftFence3AckOk]

theorem solution : Autoprize.Statement := by
  intro l f a q
  exact (exactSeal l f a q).mp

#print axioms solution
