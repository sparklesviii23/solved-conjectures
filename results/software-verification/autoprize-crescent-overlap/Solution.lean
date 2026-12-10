import Spec
import Std

open Autoprize

private theorem boundedExcess (n w r : Nat) (hw : w ≤ n) (hr : r ≤ n) :
    w+r-n ≤ min w r := by omega

theorem solution : Autoprize.Statement := by
  intro n w r hw hr h
  omega

#print axioms solution
