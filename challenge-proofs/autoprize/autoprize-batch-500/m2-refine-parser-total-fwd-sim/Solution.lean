import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineParserTotal0Abs, PM2RefineParserTotal0ConcStep, PM2RefineParserTotal0SpecStep]
  omega

#print axioms solution
