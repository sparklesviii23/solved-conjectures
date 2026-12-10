import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b hb
  unfold PM2RefineParserTotal2Decode PM2RefineParserTotal2Encode
  apply Prod.ext
  · dsimp
    omega
  · dsimp
    omega

#print axioms solution
