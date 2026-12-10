import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [Autoprize.PO2HaFailRtoFailoverCap3CanEvict] at h
  omega

#print axioms solution
