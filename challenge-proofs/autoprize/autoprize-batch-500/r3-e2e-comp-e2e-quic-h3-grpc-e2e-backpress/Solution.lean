import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b c cap ha hb hc
  unfold PE2eQuicH3Grpc2TotalMem
  omega

#print axioms solution
