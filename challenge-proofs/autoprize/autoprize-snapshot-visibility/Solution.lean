import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro xmin xmax s1 s2 hstep hlast h
  have hstart : xmin ≤ s1 := (of_decide_eq_true h).1
  exact decide_eq_true ⟨Nat.le_trans hstart hstep, hlast⟩

#print axioms solution
