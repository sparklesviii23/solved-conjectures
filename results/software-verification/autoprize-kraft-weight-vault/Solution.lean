import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a w cap b h
  unfold PD2CompressDeflateHuffKraft3AddSym at h
  split at h
  · cases h; omega
  · contradiction

#print axioms solution
