import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [PO2HaFailDnsTtlConverge3CanEvict] at h
  omega

#print axioms solution
