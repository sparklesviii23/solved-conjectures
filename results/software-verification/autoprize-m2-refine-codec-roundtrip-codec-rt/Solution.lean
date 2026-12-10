import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b hb
  apply Prod.ext
  · change (a * 256 + b) / 256 = a
    omega
  · change (a * 256 + b) % 256 = b
    omega

#print axioms solution
