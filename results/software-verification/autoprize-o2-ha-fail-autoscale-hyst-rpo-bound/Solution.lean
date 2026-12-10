import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro p r m h
  simp [PO2HaFailAutoscaleHyst5WriteOk] at h
  omega

#print axioms solution
