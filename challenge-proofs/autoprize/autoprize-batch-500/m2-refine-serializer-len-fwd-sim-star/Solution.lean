import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => intro c; rfl
  | succ n ih =>
    intro c
    simp only [PM2RefineSerializerLen1ConcN, PM2RefineSerializerLen1SpecN, ih]
    apply congrArg
    simp only [PM2RefineSerializerLen1Abs]
    omega

#print axioms solution
