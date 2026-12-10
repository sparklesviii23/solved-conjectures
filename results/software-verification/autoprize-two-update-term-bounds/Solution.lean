import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro c r1 r2
  change c ≤ max (max c r1) r2 ∧ r1 ≤ max (max c r1) r2
  exact ⟨Nat.le_trans (Nat.le_max_left c r1) (Nat.le_max_left _ r2),
    Nat.le_trans (Nat.le_max_right c r1) (Nat.le_max_left _ r2)⟩

#print axioms solution
