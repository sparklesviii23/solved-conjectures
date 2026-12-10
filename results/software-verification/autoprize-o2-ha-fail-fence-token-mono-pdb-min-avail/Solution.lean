import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [Autoprize.PO2HaFailFenceTokenMono3CanEvict] at h
  omega

#print axioms solution
