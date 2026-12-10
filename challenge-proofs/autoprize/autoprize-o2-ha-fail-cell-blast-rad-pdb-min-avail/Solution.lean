import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [PO2HaFailCellBlastRad3CanEvict] at h
  omega

#print axioms solution
