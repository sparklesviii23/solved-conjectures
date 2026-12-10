import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro c r1 r2
  unfold Autoprize.PRaftPrevoteTerm1UpdateTerm
  omega

#print axioms solution
