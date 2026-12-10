import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro e b h
  simp [Autoprize.PO2HaFailChaosFaultSafe6ShouldRollback, h]

#print axioms solution
