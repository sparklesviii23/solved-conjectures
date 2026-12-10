import Spec
import Std

open Autoprize

private theorem still (s : PZ1ClosureFullHaDrain7Server) :
    PZ1ClosureFullHaDrain7Stop (PZ1ClosureFullHaDrain7Stop s) = PZ1ClosureFullHaDrain7Stop s := by
  simp [PZ1ClosureFullHaDrain7Stop, Nat.max_assoc]

theorem solution : Autoprize.Statement := by
  intro s
  exact ⟨rfl, rfl, Nat.le_max_right _ _⟩

#print axioms solution
