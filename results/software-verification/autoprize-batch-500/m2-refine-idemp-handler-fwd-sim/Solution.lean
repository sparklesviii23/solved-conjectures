import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineIdempHandler0Abs, PM2RefineIdempHandler0ConcStep, PM2RefineIdempHandler0SpecStep]
  omega

#print axioms solution
