import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b
  simp [PM2RefineCodecRoundtrip6Off2, Nat.mod_one]

#print axioms solution
