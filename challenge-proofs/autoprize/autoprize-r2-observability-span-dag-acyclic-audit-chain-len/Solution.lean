import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro k
  induction k with
  | zero => intro l; rfl
  | succ k ih =>
    intro l
    rw [PSpanDagAcyclic9AppendN, ih]
    omega

#print axioms solution
