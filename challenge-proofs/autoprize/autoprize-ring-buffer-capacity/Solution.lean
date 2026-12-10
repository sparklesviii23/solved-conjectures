import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r hOrder hCap
  by_cases h : r.tail - r.head < 1024
  · simp only [Autoprize.PSpscRingBounds1Push, ite_eq_left h]
    constructor <;> omega
  · simpa only [Autoprize.PSpscRingBounds1Push, ite_eq_right h] using And.intro hOrder hCap

#print axioms solution
