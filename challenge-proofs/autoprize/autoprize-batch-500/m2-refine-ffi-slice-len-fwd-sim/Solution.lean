import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineFfiSliceLen0Abs, PM2RefineFfiSliceLen0ConcStep, PM2RefineFfiSliceLen0SpecStep]
  omega

#print axioms solution
