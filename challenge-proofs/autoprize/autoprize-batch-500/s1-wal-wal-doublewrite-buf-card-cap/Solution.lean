import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s ok
  cases ok <;> simp [PWalDoublewriteBuf7Record] <;> omega

#print axioms solution
