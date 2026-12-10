import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c d cap ha hb hc hd
  unfold PZ1ClosureFullServerAll2TotalRam
  omega

#print axioms solution
