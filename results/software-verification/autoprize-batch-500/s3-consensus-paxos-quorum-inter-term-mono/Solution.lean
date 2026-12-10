import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro c r1 r2
  unfold Autoprize.PPaxosQuorumInter1UpdateTerm
  omega

#print axioms solution
