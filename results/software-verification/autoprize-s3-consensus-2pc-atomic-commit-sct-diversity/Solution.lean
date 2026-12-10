import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro ops h
  simp [Autoprize.P2pcAtomicCommit4QuorumMet] at h
  omega

#print axioms solution
