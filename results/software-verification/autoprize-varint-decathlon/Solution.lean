import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro b n h
  unfold PD1CodecProtoVarint10b5StepVarint at h
  split at h
  · cases h; omega
  · contradiction

#print axioms solution
