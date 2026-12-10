import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c h
  have bad : ¬ 128 ≤ c := by omega
  simp [PD1CodecUtf8Surrogate3Valid2Byte, bad]

#print axioms solution
