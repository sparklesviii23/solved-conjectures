import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro rs
  induction rs with
  | nil => intro s h; exact h
  | cons b bs ih =>
    intro s h
    change (PE2eDrainZeroLoss9ExecAll (PE2eDrainZeroLoss9Exec s b) bs).mutations ≤ (PE2eDrainZeroLoss9ExecAll (PE2eDrainZeroLoss9Exec s b) bs).auditLen
    apply ih
    cases b <;> simp [PE2eDrainZeroLoss9Exec] <;> omega

#print axioms solution
