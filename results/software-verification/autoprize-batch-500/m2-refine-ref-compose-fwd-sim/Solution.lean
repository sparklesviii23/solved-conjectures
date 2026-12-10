import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineRefCompose0Abs, PM2RefineRefCompose0ConcStep, PM2RefineRefCompose0SpecStep]
  omega

#print axioms solution
