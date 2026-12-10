import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro e b h
  simp [Autoprize.PO2HaFailRtoFailoverCap6ShouldRollback, h]

#print axioms solution
