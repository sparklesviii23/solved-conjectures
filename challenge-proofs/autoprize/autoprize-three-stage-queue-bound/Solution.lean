import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro q1 q2 q3 cap h1 h2 h3
  unfold Autoprize.PE2eWalRaftMvcc2TotalMem
  omega

#print axioms solution
