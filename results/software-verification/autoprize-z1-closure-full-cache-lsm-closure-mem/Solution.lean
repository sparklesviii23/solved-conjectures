import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c d cap ha hb hc hd
  unfold PZ1ClosureFullCacheLsm2TotalRam
  omega

#print axioms solution
