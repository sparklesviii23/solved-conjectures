import Spec
import Std

open Autoprize

private def marks : List Bool → Nat
  | [] => 0
  | true :: xs => marks xs + 1
  | false :: xs => marks xs

private theorem twin_count (xs : List Bool) (s : PZ1ClosureFullCacheLsm9State) :
    (PZ1ClosureFullCacheLsm9Run s xs).muts = s.muts + marks xs ∧
    (PZ1ClosureFullCacheLsm9Run s xs).audits = s.audits + marks xs := by
  induction xs generalizing s with
  | nil => exact ⟨rfl, rfl⟩
  | cons b xs ih =>
    cases b with
    | false => exact ih s
    | true =>
      let v := PZ1ClosureFullCacheLsm9Step s true
      obtain ⟨hm, ha⟩ := ih v
      change (PZ1ClosureFullCacheLsm9Run v xs).muts = s.muts + 1 + marks xs at hm
      change (PZ1ClosureFullCacheLsm9Run v xs).audits = s.audits + 1 + marks xs at ha
      change (PZ1ClosureFullCacheLsm9Run v xs).muts = s.muts + (marks xs + 1) ∧
        (PZ1ClosureFullCacheLsm9Run v xs).audits = s.audits + (marks xs + 1)
      omega

theorem solution : Autoprize.Statement := by
  intro xs s h
  obtain ⟨hm, ha⟩ := twin_count xs s
  rw [hm, ha]
  exact Nat.add_le_add_right h _

#print axioms solution
