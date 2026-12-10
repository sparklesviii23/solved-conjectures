import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineSerializerLen0Abs, PM2RefineSerializerLen0ConcStep, PM2RefineSerializerLen0SpecStep]
  omega

#print axioms solution
