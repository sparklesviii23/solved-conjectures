import Std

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

#print axioms Fischer.prefix_nonnegative
#print axioms Fischer.prefix_positive_of_crossing
