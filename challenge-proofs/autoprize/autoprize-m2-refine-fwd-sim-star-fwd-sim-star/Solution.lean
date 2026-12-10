import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => intro c; rfl
  | succ n ih =>
    intro c
    change PM2RefineFwdSimStar1Abs (PM2RefineFwdSimStar1ConcN n (c.1+1,c.2)) = PM2RefineFwdSimStar1SpecN n (PM2RefineFwdSimStar1Abs c + 1)
    rw [ih]
    congr 1
    unfold PM2RefineFwdSimStar1Abs
    omega

#print axioms solution
