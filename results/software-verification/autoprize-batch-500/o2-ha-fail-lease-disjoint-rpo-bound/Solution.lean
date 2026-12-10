import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro p r m h
  simp [Autoprize.PO2HaFailLeaseDisjoint5WriteOk] at h
  omega

#print axioms solution
