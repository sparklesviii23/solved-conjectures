import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c k
  change c.emitted + min c.buffered k + (c.buffered - min c.buffered k) = c.emitted + c.buffered
  have hl := Nat.min_le_left c.buffered k
  omega

#print axioms solution
