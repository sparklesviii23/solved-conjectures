import Std

/- The inference rules used by the reader of a Node Kayles certificate.
   A true judgment asserts G(x) = t. A false judgment asserts G(x) ≠ t.
   Board parsing, the decomposition into components and the finite
   traversal are implemented separately in check.cpp. -/
namespace Kayles
variable {α : Type} (Move : α → α → Prop) (G : α → Nat)

inductive Cert : α → Nat → Bool → Prop where
  | base {x t b} (direct : b = true ↔ G x = t) : Cert x t b
  | exactValue {x t}
      (missing : ∀ y, Move x y → Cert y t false)
      (w : ∀ j : Nat, j < t → α) (legal : ∀ j h, Move x (w j h))
      (smaller : ∀ j h, Cert (w j h) j true) : Cert x t true
  | present {x y t} (legal : Move x y) (option : Cert y t true) : Cert x t false
  | gap {x t j} (lt : j < t)
      (missing : ∀ y, Move x y → Cert y j false) : Cert x t false
  | split {x a b t u yes} (independent : G x = G a ^^^ G b)
      (part : Cert a u true) (rest : Cert b (u ^^^ t) yes) : Cert x t yes
  | symmetry {x y t b} (iso : G x = G y) (other : Cert y t b) : Cert x t b

theorem cancel (a b t : Nat) : (a ^^^ b = t) ↔ b = a ^^^ t := by
  constructor
  · intro h
    rw [← h, ← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]
  · intro h
    rw [h, ← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]

theorem sound (absent : ∀ x y, Move x y → G y ≠ G x)
    (below : ∀ x j, j < G x → ∃ y, Move x y ∧ G y = j)
    {x : α} {t : Nat} {b : Bool} (p : Cert Move G x t b) : b = true ↔ G x = t := by
  induction p with
  | base h => exact h
  | @exactValue x t _ w moves _ ih ih' =>
    suffices G x = t by simp [this]
    apply Nat.le_antisymm
    · apply Nat.le_of_not_lt
      intro h
      obtain ⟨y,legal,eq⟩ := below x t h
      exact Bool.false_ne_true ((ih y legal).mpr eq)
    · apply Nat.le_of_not_lt
      intro h
      exact absent x _ (moves (G x) h) ((ih' (G x) h).mp rfl)
  | @present x y t legal _ ih =>
    have ne : G x ≠ t := fun h => absent x y legal ((ih.mp rfl).trans h.symm)
    simp [ne]
  | @gap x t j lt _ ih =>
    have ne : G x ≠ t := by
      intro h
      obtain ⟨y,legal,eq⟩ := below x j (h.symm ▸ lt)
      exact Bool.false_ne_true ((ih y legal).mpr eq)
    simp [ne]
  | split independent _ _ left right =>
    rw [independent, left.mp rfl, cancel]
    exact right
  | symmetry iso _ ih => rw [iso]; exact ih

#print axioms cancel
#print axioms sound
end Kayles
