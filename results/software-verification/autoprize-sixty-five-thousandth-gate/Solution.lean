import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro t u a b ha hb he
  unfold PD1CodecCborCanonical7FrameHdr at he
  omega

#print axioms solution
