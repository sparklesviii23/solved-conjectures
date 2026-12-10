import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro c r
  unfold Autoprize.PPromLabelCard3ApplyRec
  exact Nat.max_eq_left (Nat.le_max_right c r)

#print axioms solution
