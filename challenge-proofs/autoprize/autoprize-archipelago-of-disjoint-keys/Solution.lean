import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l₁ h₁ l₂ h₂ k hmem hfirst hsecond
  exact (Nat.not_le_of_gt hmem) (Nat.le_trans hsecond.1 hfirst.2)

#print axioms solution
