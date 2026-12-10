import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PMvccVisPred0Visible
  intro lo hi a b h1 h2 vis
  simp only [decide_eq_true_eq] at vis ⊢
  exact ⟨Nat.le_trans vis.1 h1, h2⟩

#print axioms solution
