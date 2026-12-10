import Spec
import Std

open Autoprize

private theorem seam (e : Nat) : PTcp3wayHs7OrderKey e 65 = PTcp3wayHs7OrderKey (e+1) 0 := by
  unfold PTcp3wayHs7OrderKey
  omega

theorem solution : Autoprize.Statement := by
  intro e1 e2 s1 s2 he hs
  unfold PTcp3wayHs7OrderKey
  omega

#print axioms solution
