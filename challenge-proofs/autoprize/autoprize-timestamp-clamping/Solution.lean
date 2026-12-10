import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro s e
  change s ≤ max s e ∧ max s e - s + s = max s e
  exact ⟨Nat.le_max_left s e, Nat.sub_add_cancel (Nat.le_max_left s e)⟩

#print axioms solution
