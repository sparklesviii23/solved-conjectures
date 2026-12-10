import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro reqs
  induction reqs with
  | nil => intro s h; exact h
  | cons req reqs ih =>
    intro s h
    change (Autoprize.PZ1ClosureFullMsgEos9Run (Autoprize.PZ1ClosureFullMsgEos9Step s req) reqs).muts ≤
      (Autoprize.PZ1ClosureFullMsgEos9Run (Autoprize.PZ1ClosureFullMsgEos9Step s req) reqs).audits
    apply ih
    cases req <;> simp [Autoprize.PZ1ClosureFullMsgEos9Step] <;> omega

#print axioms solution
