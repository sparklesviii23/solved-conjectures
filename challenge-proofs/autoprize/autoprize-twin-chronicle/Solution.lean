import Spec
import Std

open Autoprize

private def marked : List Bool → Nat
  | [] => 0
  | true :: xs => marked xs + 1
  | false :: xs => marked xs

private theorem counts (xs : List Bool) (s : PE2eAuditChainEnd9Sys) :
    (PE2eAuditChainEnd9ExecAll s xs).mutations = s.mutations + marked xs ∧
    (PE2eAuditChainEnd9ExecAll s xs).auditLen = s.auditLen + marked xs := by
  induction xs generalizing s with
  | nil => exact ⟨rfl,rfl⟩
  | cons h t ih =>
    cases h with
    | false => exact ih s
    | true =>
      let v := PE2eAuditChainEnd9Exec s true
      obtain ⟨ha,hb⟩ := ih v
      change (PE2eAuditChainEnd9ExecAll v t).mutations = s.mutations + (marked t + 1) ∧
        (PE2eAuditChainEnd9ExecAll v t).auditLen = s.auditLen + (marked t + 1)
      change (PE2eAuditChainEnd9ExecAll v t).mutations = s.mutations + 1 + marked t at ha
      change (PE2eAuditChainEnd9ExecAll v t).auditLen = s.auditLen + 1 + marked t at hb
      omega

theorem solution : Autoprize.Statement := by
  intro xs s hs
  obtain ⟨h1,h2⟩ := counts xs s
  omega

#print axioms solution
