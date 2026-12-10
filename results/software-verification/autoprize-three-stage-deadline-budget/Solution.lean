import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro b x y z
  unfold Autoprize.PE2eBackpressFull3Rem
  omega

#print axioms solution
