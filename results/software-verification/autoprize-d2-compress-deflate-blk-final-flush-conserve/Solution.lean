import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c k
  unfold PD2CompressDeflateBlkFinal9Flush
  dsimp only
  have b := Nat.min_le_left c.buffered k
  omega

#print axioms solution
