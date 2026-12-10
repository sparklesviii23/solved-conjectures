import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro r m h
  simp [PEbrGracePeriod4CanFree] at h
  omega

#print axioms solution
