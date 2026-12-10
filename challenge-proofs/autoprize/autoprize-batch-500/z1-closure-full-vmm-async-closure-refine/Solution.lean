import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro f g h x hf hg hh
  exact Nat.le_trans (hh (g (f x))) (Nat.le_trans (hg (f x)) (hf x))

#print axioms solution
