import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l r m n x hx
  change min l m ≤ x ∧ x ≤ max r n
  rcases hx with ⟨hl,hr⟩ | ⟨hm,hn⟩
  · exact ⟨Nat.le_trans (Nat.min_le_left ..) hl, Nat.le_trans hr (Nat.le_max_left ..)⟩
  · exact ⟨Nat.le_trans (Nat.min_le_right ..) hm, Nat.le_trans hn (Nat.le_max_right ..)⟩

#print axioms solution
