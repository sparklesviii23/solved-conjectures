import Spec
import Std

open Autoprize

private theorem occupancy (r : PSlabAlignDisjoint1Ring)
    (h : r.head ≤ r.tail) (hcap : r.tail-r.head ≤ 4096) :
    (PSlabAlignDisjoint1Push r).tail-(PSlabAlignDisjoint1Push r).head =
      min (r.tail-r.head+1) 4096 := by
  unfold PSlabAlignDisjoint1Push
  split <;> (try dsimp) <;> omega

theorem solution : Autoprize.Statement := by
  intro r h hc
  constructor
  · unfold PSlabAlignDisjoint1Push
    split <;> (try dsimp) <;> omega
  · rw [occupancy r h hc]
    exact Nat.min_le_right ..

#print axioms solution
