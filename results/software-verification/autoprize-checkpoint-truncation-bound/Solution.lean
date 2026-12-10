import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r s
  exact ⟨Nat.min_le_left r s, Nat.min_le_right r s⟩

#print axioms solution
