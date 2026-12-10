import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro lo1 hi1 lo2 hi2 k h ha hb
  have h1 : k ≤ hi1 := ha.2
  have h2 : lo2 ≤ k := hb.1
  omega

#print axioms solution
