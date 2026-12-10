import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro reqs
  induction reqs with
  | nil => intro st h; exact h
  | cons flag tail ih =>
    intro st h
    apply ih (PZ1ClosureFull0rttIdemp9Step st flag)
    cases flag <;> simp [PZ1ClosureFull0rttIdemp9Step] <;> omega

#print axioms solution
