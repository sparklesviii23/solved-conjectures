import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineCodecRoundtrip0Abs, PM2RefineCodecRoundtrip0ConcStep, PM2RefineCodecRoundtrip0SpecStep]
  omega

#print axioms solution
