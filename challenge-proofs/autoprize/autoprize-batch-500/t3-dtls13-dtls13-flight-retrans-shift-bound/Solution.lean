import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro h s hs
  simp [PDtls13FlightRetrans2Shift, hs]
  omega

#print axioms solution
