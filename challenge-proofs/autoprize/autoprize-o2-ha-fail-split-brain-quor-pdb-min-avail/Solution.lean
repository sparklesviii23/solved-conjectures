import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [Autoprize.PO2HaFailSplitBrainQuor3CanEvict] at h
  omega

#print axioms solution
