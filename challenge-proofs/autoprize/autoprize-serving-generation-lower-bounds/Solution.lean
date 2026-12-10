import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro g r
  exact ⟨Nat.le_max_left g r, Nat.le_max_right g r⟩

#print axioms solution
