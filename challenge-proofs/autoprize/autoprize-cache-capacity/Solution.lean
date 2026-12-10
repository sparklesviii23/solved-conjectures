import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro ops
  induction ops with
  | nil => intro sz hs; exact hs
  | cons op ops ih =>
    intro sz hs
    change Autoprize.PMvccGcHorizon7Run (Autoprize.PMvccGcHorizon7Put sz op) ops ≤ 1000
    apply ih
    cases op <;> simp [Autoprize.PMvccGcHorizon7Put] <;> omega

#print axioms solution
