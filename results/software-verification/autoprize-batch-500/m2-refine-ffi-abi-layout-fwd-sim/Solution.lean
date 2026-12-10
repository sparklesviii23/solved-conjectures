import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro c
  simp only [PM2RefineFfiAbiLayout0Abs, PM2RefineFfiAbiLayout0ConcStep, PM2RefineFfiAbiLayout0SpecStep]
  omega

#print axioms solution
