import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [Autoprize.PO2HaFailChaosFaultSafe3CanEvict] at h
  omega

#print axioms solution
