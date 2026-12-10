import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c lo hi
  simp [PD1CodecUtf8Surrogate2ValidScalar, lo, hi]

#print axioms solution
