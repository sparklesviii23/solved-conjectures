import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => intro c; rfl
  | succ n ih =>
    intro c
    simp only [PM2RefineBwdSimSafety1ConcN, PM2RefineBwdSimSafety1SpecN, ih]
    apply congrArg
    simp only [PM2RefineBwdSimSafety1Abs]
    omega

#print axioms solution
