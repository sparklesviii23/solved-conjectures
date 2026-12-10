import Spec
import Std

open Autoprize

private theorem nearest (n : Nat) : n ≤ PWalAriesRedo4Align n ∧ PWalAriesRedo4Align n < n + 8 ∧ PWalAriesRedo4Align n % 8 = 0 := by
  unfold PWalAriesRedo4Align
  omega

theorem solution : Autoprize.Statement := by
  intro n
  have h := nearest n
  exact ⟨h.1, h.2.2⟩

#print axioms solution
