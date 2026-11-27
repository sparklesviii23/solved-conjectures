import Std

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

#print axioms Fischer.lowest_weights_bound
