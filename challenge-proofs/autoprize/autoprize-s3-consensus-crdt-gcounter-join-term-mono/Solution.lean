import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c r₁ r₂
  dsimp [PCrdtGcounterJoin1UpdateTerm]
  omega

#print axioms solution
