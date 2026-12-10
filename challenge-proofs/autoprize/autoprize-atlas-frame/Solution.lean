import Spec
import Std

open Autoprize

private theorem exactAdvance (u f v : Nat) (h : PSlabAlignDisjoint7AllocFrame u f = some v) :
    v = u + f ∧ u + f ≤ 4096 := by
  unfold PSlabAlignDisjoint7AllocFrame at h
  split at h
  · injection h with e
    exact ⟨e.symm, by assumption⟩
  · contradiction

theorem solution : Autoprize.Statement := by
  intro u f v hv
  obtain ⟨he,hc⟩ := exactAdvance u f v hv
  omega

#print axioms solution
