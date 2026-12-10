import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineCodecCanonInj0Abs, PM2RefineCodecCanonInj0ConcStep, PM2RefineCodecCanonInj0SpecStep]
  omega

#print axioms solution
