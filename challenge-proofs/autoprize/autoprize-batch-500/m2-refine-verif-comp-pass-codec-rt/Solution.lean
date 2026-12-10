import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b hb
  unfold PM2RefineVerifCompPass2Decode PM2RefineVerifCompPass2Encode
  apply Prod.ext
  · dsimp
    omega
  · dsimp
    omega

#print axioms solution
