import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s1 v1 s2 v2
  unfold PLsmMemtableFreeze5Resolve
  split <;> simp_all <;> omega

#print axioms solution
