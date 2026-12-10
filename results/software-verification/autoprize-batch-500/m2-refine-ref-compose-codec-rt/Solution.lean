import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b hb
  unfold PM2RefineRefCompose2Decode PM2RefineRefCompose2Encode
  apply Prod.ext
  · dsimp
    omega
  · dsimp
    omega

#print axioms solution
