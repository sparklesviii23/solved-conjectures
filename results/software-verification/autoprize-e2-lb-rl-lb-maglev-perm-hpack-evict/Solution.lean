import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro cur entry mx
  simp only [Autoprize.PLbMaglevPerm4Insert]
  split
  · omega
  · split <;> omega

#print axioms solution
