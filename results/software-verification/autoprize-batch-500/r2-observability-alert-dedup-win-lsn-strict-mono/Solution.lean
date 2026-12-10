import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l a b ha hb
  unfold PAlertDedupWin0Append
  omega

#print axioms solution
