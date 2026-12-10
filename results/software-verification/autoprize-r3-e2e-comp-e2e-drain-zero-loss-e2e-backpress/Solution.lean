import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c cap ha hb hc
  unfold PE2eDrainZeroLoss2TotalMem
  omega

#print axioms solution
