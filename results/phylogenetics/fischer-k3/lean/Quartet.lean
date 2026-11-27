import Std

namespace Fischer.Quartet

inductive State where
  | zero
  | one
  | both
  deriving DecidableEq

def state (b : Bool) : State := if b then .one else .zero

def merge (a b : State) : State × Nat :=
  match a, b with
  | .both, s | s, .both => (s, 0)
  | .zero, .zero => (.zero, 0)
  | .one, .one => (.one, 0)
  | _, _ => (.both, 1)

def quartet (a b c d : Bool) : State × Nat :=
  let left := merge (state a) (state b)
  let right := merge (state c) (state d)
  let root := merge left.1 right.1
  (root.1, left.2 + right.2 + root.2)

theorem root_unchanged (a b c d : Bool) : (quartet a b c d).1 = (quartet a c b d).1 := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem changing_score_has_ambiguous_root (a b c d : Bool)
    (different : (quartet a b c d).2 ≠ (quartet a c b d).2) :
    (quartet a b c d).1 = .both := by
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp_all [quartet, merge, state]

theorem increasing_coefficients_bound (b j : Nat) (h : j ≤ b) (positive : 0 < b) :
    j*(b+j) < 2*b*(b+1) := by
  have lower : j*(b+j) ≤ b*(b+b) := Nat.mul_le_mul h (by omega)
  have upper : (b+b)*b < (b+b)*(b+1) := by
    exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  have left : b*(b+b) = (b+b)*b := Nat.mul_comm _ _
  have right : b+b = 2*b := by omega
  rw [← right]
  rw [left] at lower
  exact Nat.lt_of_le_of_lt lower upper

end Fischer.Quartet

#print axioms Fischer.Quartet.root_unchanged
#print axioms Fischer.Quartet.changing_score_has_ambiguous_root
#print axioms Fischer.Quartet.increasing_coefficients_bound
