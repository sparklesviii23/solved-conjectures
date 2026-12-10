import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineWasmMemBounds0Abs, PM2RefineWasmMemBounds0ConcStep, PM2RefineWasmMemBounds0SpecStep]
  omega

#print axioms solution
