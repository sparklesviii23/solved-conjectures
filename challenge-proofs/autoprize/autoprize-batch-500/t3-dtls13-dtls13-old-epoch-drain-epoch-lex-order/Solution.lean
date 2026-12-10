import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro e1 e2 s1 s2 he hs
  unfold PDtls13OldEpochDrain7OrderKey
  omega

#print axioms solution
