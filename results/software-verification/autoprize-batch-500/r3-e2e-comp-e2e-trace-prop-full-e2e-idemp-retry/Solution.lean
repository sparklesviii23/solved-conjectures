import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  have fixed : ∀ k c : Nat, PE2eTracePropFull4RetryN k (true, c) = (true, c) := by
    intro k
    induction k with
    | zero => intro c; rfl
    | succ k ih => intro c; exact ih c
  intro k c hk
  cases k with
  | zero => omega
  | succ k =>
    change (PE2eTracePropFull4RetryN k (true, c + 1)).2 = c + 1
    rw [fixed]

#print axioms solution
