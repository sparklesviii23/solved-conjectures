/-
  Solved Conjectures · fischer-k3
  Lean 4 companion to "Maximum parsimony recovers every binary tree from its
  score-three characters at the sharp bound n ≥ 12" (Pomirleanu Vlad-Andrei).

  Scope: these are the supporting lemmas named in Section 8 of the paper.
  The main theorem itself combines written proof and exact computation and is
  not stated here. Core Lean and Std only; no Mathlib.

  §1 Parsimony scoring and the one-tip bound          (Lemma 4.3)
  §2 Cumulative crossing identity                     (truncated margins)
  §3 Lowest-weights bound                             (counting certificates)
  §4 Balanced quartets                                (Theorem 7.1)
-/
import Std

/-! ## §1 Parsimony scoring and the one-tip bound -/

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

/-! ## §2 Cumulative crossing identity -/

namespace Fischer

abbrev Scores := List (Nat × Nat)

def prefixMargin (k : Nat) (scores : Scores) : Int :=
  (scores.map fun (a, b) => if a ≤ k then (b : Int) - a else 0).sum

def clippedMargin (k : Nat) (scores : Scores) : Int :=
  (scores.map fun (a, b) => ((min b k : Nat) : Int) - min a k).sum

def crossing (k a b : Nat) : Int :=
  if a ≤ k then if b ≤ k then 0 else (b : Int) - k
  else if b ≤ k then (k : Int) - b else 0

theorem crossing_nonnegative (k a b : Nat) : 0 ≤ crossing k a b := by
  unfold crossing
  split <;> split <;> omega

theorem crossing_identity (k a b : Nat) :
    (if a ≤ k then (b : Int) - a else 0) =
      ((min b k : Nat) : Int) - min a k + crossing k a b := by
  unfold crossing
  by_cases ha : a ≤ k <;> by_cases hb : b ≤ k <;>
    simp [ha, hb, Nat.min_def] <;> omega

theorem prefix_identity (k : Nat) (scores : Scores) :
    prefixMargin k scores =
      clippedMargin k scores + (scores.map fun x => crossing k x.1 x.2).sum := by
  induction scores with
  | nil => simp [prefixMargin, clippedMargin]
  | cons entry rest ih =>
    rcases entry with ⟨a, b⟩
    simp only [prefixMargin, clippedMargin, List.map_cons, List.sum_cons] at ih ⊢
    have h := crossing_identity k a b
    omega

theorem intSum_perm {xs ys : List Int} (h : xs.Perm ys) : xs.sum = ys.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ a b => exact a.trans b

theorem clipped_eq_zero (k : Nat) (scores : Scores)
    (histogram : (scores.map Prod.fst).Perm (scores.map Prod.snd)) :
    clippedMargin k scores = 0 := by
  have splitSum (xs : Scores) : clippedMargin k xs =
      ((xs.map fun x => ((min x.2 k : Nat) : Int)).sum -
        (xs.map fun x => ((min x.1 k : Nat) : Int)).sum) := by
    induction xs with
    | nil => simp [clippedMargin]
    | cons entry rest ih =>
      rcases entry with ⟨a, b⟩
      simp only [clippedMargin, List.map_cons, List.sum_cons] at ih ⊢
      omega
  have h := histogram.map (fun x => ((min x k : Nat) : Int))
  have sums := intSum_perm h
  simp only [List.map_map, Function.comp_def] at sums
  rw [splitSum, sums, Int.sub_self]

theorem prefix_nonnegative (k : Nat) (scores : Scores)
    (histogram : (scores.map Prod.fst).Perm (scores.map Prod.snd)) :
    0 ≤ prefixMargin k scores := by
  rw [prefix_identity, clipped_eq_zero k scores histogram, Int.zero_add]
  clear histogram
  induction scores with
  | nil => simp
  | cons entry rest ih =>
    rcases entry with ⟨a, b⟩
    simp only [List.map_cons, List.sum_cons]
    have h := crossing_nonnegative k a b
    omega

theorem sum_crossing_pos (k : Nat) (scores : Scores) (a b : Nat)
    (entry : (a, b) ∈ scores) (positive : 0 < crossing k a b) :
    0 < (scores.map fun x => crossing k x.1 x.2).sum := by
  have nonnegative (xs : Scores) : 0 ≤ (xs.map fun x => crossing k x.1 x.2).sum := by
    induction xs with
    | nil => simp
    | cons pair tail ih =>
      rcases pair with ⟨i, j⟩
      simp only [List.map_cons, List.sum_cons]
      have h := crossing_nonnegative k i j
      omega
  induction scores with
  | nil => simp at entry
  | cons pair rest ih =>
    rcases pair with ⟨i, j⟩
    simp only [List.map_cons, List.sum_cons]
    rcases List.mem_cons.mp entry with equal | inRest
    · cases equal
      have h := nonnegative rest
      omega
    · have h := crossing_nonnegative k i j
      have tail := ih inRest
      omega

theorem prefix_positive_of_crossing (k : Nat) (scores : Scores)
    (histogram : (scores.map Prod.fst).Perm (scores.map Prod.snd))
    (a b : Nat) (entry : (a, b) ∈ scores) (low : a ≤ k) (high : k < b) :
    0 < prefixMargin k scores := by
  rw [prefix_identity, clipped_eq_zero k scores histogram, Int.zero_add]
  apply sum_crossing_pos k scores a b entry
  simp [crossing, low, Nat.not_le.mpr high]
  omega

end Fischer

/-! ## §3 Lowest-weights bound -/

namespace Fischer

private theorem prefix_add_small (a : Nat) (xs : List Nat) (count : Nat)
    (small : ∀ b ∈ xs, a ≤ b) (fits : count ≤ xs.length) :
    (xs.take (count-1)).sum + (if count = 0 then 0 else a) ≤ (xs.take count).sum := by
  cases count with
  | zero => simp
  | succ k =>
    have inRange : k < xs.length := by omega
    have atLeast : a ≤ xs[k] := small xs[k] (List.getElem_mem inRange)
    rw [List.take_succ_eq_append_getElem inRange, List.sum_append_nat]
    simp only [Nat.add_sub_cancel, Nat.succ_ne_zero, ite_false, List.sum_cons, List.sum_nil,
      Nat.add_zero]
    omega

theorem lowest_weights_bound (all selected : List Nat)
    (sub : selected.Sublist all) (sorted : all.Pairwise (· ≤ ·)) :
    (all.take selected.length).sum ≤ selected.sum := by
  induction sub with
  | slnil => simp
  | @cons xs ys a sub ih =>
    have tail := (List.pairwise_cons.mp sorted).2
    have small := (List.pairwise_cons.mp sorted).1
    have prior := ih tail
    cases k : xs.length with
    | zero => simp
    | succ n =>
      have fits : xs.length ≤ ys.length := sub.length_le
      have bounds := prefix_add_small a ys xs.length small fits
      simp only [k, Nat.add_sub_cancel, Nat.succ_ne_zero, ite_false] at bounds
      simp only [k, List.take_succ_cons, List.sum_cons] at prior ⊢
      omega
  | @cons_cons xs ys a sub ih =>
    have tail := (List.pairwise_cons.mp sorted).2
    have prior := ih tail
    simpa using Nat.add_le_add_left prior a

end Fischer

/-! ## §4 Balanced quartets -/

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

/-! ## Axiom report -/

#print axioms Fischer.one_tip_bound
#print axioms Fischer.no_single_tip_transport
#print axioms Fischer.prefix_nonnegative
#print axioms Fischer.prefix_positive_of_crossing
#print axioms Fischer.lowest_weights_bound
#print axioms Fischer.Quartet.root_unchanged
#print axioms Fischer.Quartet.changing_score_has_ambiguous_root
#print axioms Fischer.Quartet.increasing_coefficients_bound
