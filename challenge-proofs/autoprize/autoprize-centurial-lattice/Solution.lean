import Spec
import Std

open Autoprize

private theorem overshoot (n : Nat) : PShutdownDeadline4Align n < n + 100 := by
  unfold PShutdownDeadline4Align
  omega

theorem solution : Autoprize.Statement := by
  intro n
  unfold PShutdownDeadline4Align
  omega

#print axioms solution
