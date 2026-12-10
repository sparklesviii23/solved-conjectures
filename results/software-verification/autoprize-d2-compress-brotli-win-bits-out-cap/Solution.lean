import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro xs
  induction xs with
  | nil =>
    intro used cap h
    exact h
  | cons x xs ih =>
    intro used cap h
    change PD2CompressBrotliWinBits1Stream (PD2CompressBrotliWinBits1Emit used x cap) cap xs ≤ cap
    apply ih
    unfold PD2CompressBrotliWinBits1Emit
    split
    · assumption
    · exact h

#print axioms solution
