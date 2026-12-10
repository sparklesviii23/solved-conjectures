import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro ds
  induction ds with
  | nil => intro base; exact Nat.le_refl base
  | cons d ds ih =>
    intro base
    change base ≤ Autoprize.PHdrHistMono5Accum (base + d) ds
    exact Nat.le_trans (by omega) (ih (base + d))

#print axioms solution
