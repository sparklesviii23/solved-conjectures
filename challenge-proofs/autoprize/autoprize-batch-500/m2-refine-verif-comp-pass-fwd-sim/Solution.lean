import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineVerifCompPass0Abs, PM2RefineVerifCompPass0ConcStep, PM2RefineVerifCompPass0SpecStep]
  omega

#print axioms solution
