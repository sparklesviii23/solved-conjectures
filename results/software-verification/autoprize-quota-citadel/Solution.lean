import Spec
import Std

open Autoprize
private theorem step (u : Nat) (ev : Bool × Nat) (h : u ≤ 100000) :
    PK1SyscallCgroupCpuQuota8Op u ev ≤ 100000 := by
  unfold PK1SyscallCgroupCpuQuota8Op
  split
  · split <;> omega
  · omega

theorem solution : Autoprize.Statement := by
  intro evs
  induction evs with
  | nil => intro u h; exact h
  | cons ev es ih =>
    intro u h
    exact ih _ (step u ev h)

#print axioms solution
