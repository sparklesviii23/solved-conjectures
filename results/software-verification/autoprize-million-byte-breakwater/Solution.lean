import Spec
import Std

open Autoprize

private theorem boundedStep (u x : Nat) (h : u ≤ 1048576) :
    PQ1MsgBatchSizeCap9AddMsg u x ≤ 1048576 := by
  unfold PQ1MsgBatchSizeCap9AddMsg
  split <;> assumption

theorem boundedBatch (xs : List Nat) (u : Nat) (h : u ≤ 1048576) :
    xs.foldl PQ1MsgBatchSizeCap9AddMsg u ≤ 1048576 := by
  induction xs generalizing u with
  | nil => exact h
  | cons x xs ih => exact ih _ (boundedStep u x h)

theorem solution : Autoprize.Statement := boundedStep

#print axioms solution
