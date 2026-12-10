import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro y t h
  simp [Autoprize.PPbft3f1Quorum5Commit, Nat.ne_of_lt h]

#print axioms solution
