import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro t a h
  change t ≤ min (t+a) 4096 ∧ min (t+a) 4096 ≤ 4096
  exact ⟨Nat.le_min.mpr ⟨Nat.le_add_right t a, h⟩, Nat.min_le_right _ _⟩

#print axioms solution
