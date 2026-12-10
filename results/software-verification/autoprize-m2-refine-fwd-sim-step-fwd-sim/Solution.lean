import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  change (c.1+1)+c.2 = (c.1+c.2)+1
  omega

#print axioms solution
