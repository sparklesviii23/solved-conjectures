import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro n
  exact ⟨rfl, Nat.le_max_right n.flushed n.committed⟩

#print axioms solution
