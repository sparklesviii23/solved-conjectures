import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro now due h
  simp [PQ1MsgSchemaRegCompat8Due, Nat.not_le_of_lt h]

#print axioms solution
