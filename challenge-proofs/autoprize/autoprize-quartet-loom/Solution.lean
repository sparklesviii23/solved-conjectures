import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  unfold PD1CodecB64CanonPad4B64Len
  constructor <;> omega

#print axioms solution
