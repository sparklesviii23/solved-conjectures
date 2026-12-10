import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro cur e m
  unfold Autoprize.PLbHrwRendezvous4Insert
  split
  · omega
  · split <;> omega

#print axioms solution
