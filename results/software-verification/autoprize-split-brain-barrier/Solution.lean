import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro n p q h hm
  obtain ⟨hp,hq⟩ := hm
  omega

#print axioms solution
