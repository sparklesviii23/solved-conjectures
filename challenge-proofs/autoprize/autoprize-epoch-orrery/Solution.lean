import Spec
import Std

open Autoprize

private theorem upper (cs : List Nat) (cur cap : Nat) :
    PPaxosBallotMono2Run cur cs ≤ cap ↔ cur ≤ cap ∧ ∀ x ∈ cs, x ≤ cap := by
  induction cs generalizing cur with
  | nil => simp [PPaxosBallotMono2Run]
  | cons c cs ih =>
    change (PPaxosBallotMono2Run (max cur c) cs ≤ cap) ↔ _
    rw [ih]
    simp only [Nat.max_le, List.forall_mem_cons]
    exact and_assoc

theorem solution : Autoprize.Statement := by
  intro cs cur
  exact ((upper cs cur (PPaxosBallotMono2Run cur cs)).mp (Nat.le_refl _)).1

#print axioms solution
