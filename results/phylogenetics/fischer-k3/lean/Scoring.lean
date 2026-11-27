import Std

namespace Fischer

inductive BinaryTree where
  | leaf (label : Nat)
  | join (left right : BinaryTree)
  deriving Repr

def copies : BinaryTree → Nat → Nat
  | .leaf i, j => if i = j then 1 else 0
  | .join left right, j => copies left j + copies right j

def penalty (a b : Bool) : Nat := if a = b then 0 else 1

def scoreFrom (f : Nat → Bool) : BinaryTree → Bool → Nat
  | .leaf i, parent => penalty (f i) parent
  | .join left right, parent =>
    min (scoreFrom f left false + scoreFrom f right false + penalty false parent)
      (scoreFrom f left true + scoreFrom f right true + penalty true parent)

def parsimony (t : BinaryTree) (f : Nat → Bool) : Nat :=
  min (scoreFrom f t false) (scoreFrom f t true)

private theorem min_bound (a b c d r : Nat) (h₁ : a ≤ c + r) (h₂ : b ≤ d+r) :
    min a b ≤ min c d + r := by
  by_cases h : c ≤ d
  · rw [Nat.min_eq_left h]
    exact Nat.le_trans (Nat.min_le_left _ _) h₁
  · rw [Nat.min_eq_right (by omega : d ≤ c)]
    exact Nat.le_trans (Nat.min_le_right _ _) h₂

theorem one_tip_bound_from (t : BinaryTree) (f g : Nat → Bool) (i : Nat)
    (same : ∀ j, j ≠ i → f j = g j) (s : Bool) :
    scoreFrom f t s ≤ scoreFrom g t s + copies t i := by
  induction t generalizing s with
  | leaf j =>
    by_cases eq : j = i
    · subst j
      simp only [scoreFrom, copies, ite_true]
      unfold penalty
      split <;> omega
    · simp [copies, scoreFrom, eq, same j eq]
  | join left right l r =>
    unfold scoreFrom copies
    apply min_bound
    · have hl := l false
      have hr := r false
      omega
    · have hl := l true
      have hr := r true
      omega

theorem one_tip_bound (t : BinaryTree) (f g : Nat → Bool) (i : Nat)
    (same : ∀ j, j ≠ i → f j = g j) :
    parsimony t f ≤ parsimony t g + copies t i := by
  unfold parsimony
  exact min_bound _ _ _ _ _ (one_tip_bound_from t f g i same false)
    (one_tip_bound_from t f g i same true)

theorem no_single_tip_transport (t : BinaryTree) (f g : Nat → Bool) (i k : Nat)
    (same : ∀ j, j ≠ i → f j = g j) (once : copies t i = 1)
    (saving : parsimony t f < k) :
    ¬ k < parsimony t g := by
  have bound := one_tip_bound t g f i (fun j h => (same j h).symm)
  omega

def alignment (t : BinaryTree) (characters : List (Nat → Bool)) (k : Nat) :
    List (Nat → Bool) :=
  characters.filter fun f => parsimony t f == k

def margin (t u : BinaryTree) (characters : List (Nat → Bool)) (k : Nat) : Int :=
  ((alignment t characters k).map fun f => (parsimony u f : Int) - k).sum

end Fischer

#print axioms Fischer.one_tip_bound
#print axioms Fischer.no_single_tip_transport
