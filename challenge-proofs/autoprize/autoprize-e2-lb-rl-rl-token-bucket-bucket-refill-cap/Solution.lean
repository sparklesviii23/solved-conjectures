import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro t a ht
  simp only [Autoprize.PRlTokenBucket2Refill]
  omega

#print axioms solution
