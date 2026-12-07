import Std
namespace TetrisPeriod

def orbit {α : Type} (T : α → α) (initial : α) : Nat → α
  | 0 => initial
  | n + 1 => T (orbit T initial n)

/-- The computed one-step shift propagates for every later column.
    The concrete masks, costs and full-vector equalities are checked
    separately in Python, not encoded as Lean statements here. -/
theorem shift_propagates {α : Type} (T S : α → α) (initial : α)
    (commute : ∀ a, T (S a) = S (T a)) (start p : Nat)
    (cert : orbit T initial (start + p) = S (orbit T initial start)) :
    ∀ k : Nat, orbit T initial ((start + p) + k) = S (orbit T initial (start + k)) := by
  intro k
  induction k with
  | zero => exact cert
  | succ k ih =>
    change T (orbit T initial ((start + p) + k)) = S (T (orbit T initial (start + k)))
    rw [ih, commute]

#print axioms shift_propagates
end TetrisPeriod
