import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => intro c; rfl
  | succ n ih =>
    intro c
    simp only [PM2RefineCodecRoundtrip1ConcN, PM2RefineCodecRoundtrip1SpecN, ih]
    apply congrArg
    simp only [PM2RefineCodecRoundtrip1Abs]
    omega

#print axioms solution
