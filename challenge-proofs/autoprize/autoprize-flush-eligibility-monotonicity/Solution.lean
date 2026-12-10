import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro p f1 f2 h1 h2
  have hb : p ≤ f1 := of_decide_eq_true h1
  exact decide_eq_true (Nat.le_trans hb h2)

#print axioms solution
