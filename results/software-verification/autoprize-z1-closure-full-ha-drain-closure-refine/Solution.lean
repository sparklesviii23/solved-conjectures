import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro f g h x hf hg hh
  exact Nat.le_trans (hh _) (Nat.le_trans (hg _) (hf _))

#print axioms solution
