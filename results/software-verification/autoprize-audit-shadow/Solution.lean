import Spec
import Std

open Autoprize
private theorem gap (reqs : List Bool) (s : PZ1ClosureFullRaftFence9State) :
    (PZ1ClosureFullRaftFence9Run s reqs).audits + s.muts =
      (PZ1ClosureFullRaftFence9Run s reqs).muts + s.audits := by
  induction reqs generalizing s with
  | nil => exact Nat.add_comm s.audits s.muts
  | cons b bs ih =>
    change (PZ1ClosureFullRaftFence9Run (PZ1ClosureFullRaftFence9Step s b) bs).audits + s.muts =
      (PZ1ClosureFullRaftFence9Run (PZ1ClosureFullRaftFence9Step s b) bs).muts + s.audits
    cases b with
    | false => exact ih s
    | true =>
      let t := PZ1ClosureFullRaftFence9Step s true
      have h := ih t
      change (PZ1ClosureFullRaftFence9Run t bs).audits + (s.muts + 1) =
        (PZ1ClosureFullRaftFence9Run t bs).muts + (s.audits + 1) at h
      change (PZ1ClosureFullRaftFence9Run t bs).audits + s.muts =
        (PZ1ClosureFullRaftFence9Run t bs).muts + s.audits
      omega

theorem solution : Autoprize.Statement := by
  intro reqs s h
  have hg := gap reqs s
  omega

#print axioms solution
