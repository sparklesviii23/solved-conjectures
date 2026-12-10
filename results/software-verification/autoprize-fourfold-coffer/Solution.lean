import Spec
import Std

open Autoprize

private theorem attained (c : Nat) : PZ1ClosureFullRaftFence2TotalRam c c c c = 4*c := by
  unfold PZ1ClosureFullRaftFence2TotalRam
  omega

theorem solution : Autoprize.Statement := by
  intro a b c d cap ha hb hc hd
  unfold PZ1ClosureFullRaftFence2TotalRam
  omega

#print axioms solution
