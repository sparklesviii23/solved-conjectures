import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineBwdSimSafety0Abs, PM2RefineBwdSimSafety0ConcStep, PM2RefineBwdSimSafety0SpecStep]
  omega

#print axioms solution
