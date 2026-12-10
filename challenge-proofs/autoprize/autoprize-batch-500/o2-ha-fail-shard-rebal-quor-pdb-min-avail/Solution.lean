import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [Autoprize.PO2HaFailShardRebalQuor3CanEvict] at h
  omega

#print axioms solution
