import Spec
import Std

open Autoprize

private theorem trajectory (ds : List Nat) (b : Nat) : PWalAriesRedo5Accum b ds = b + ds.sum := by
  induction ds generalizing b with
  | nil => simp [PWalAriesRedo5Accum]
  | cons x xs ih =>
    change PWalAriesRedo5Accum (b+x) xs = b + (x::xs).sum
    rw [ih]
    simp [Nat.add_assoc]

theorem solution : Autoprize.Statement := by
  intro ds b
  rw [trajectory]
  omega

#print axioms solution
