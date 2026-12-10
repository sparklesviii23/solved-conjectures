import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro k hk
  dsimp [PO2HaFailChaosFaultSafe8Healthy]
  omega

#print axioms solution
