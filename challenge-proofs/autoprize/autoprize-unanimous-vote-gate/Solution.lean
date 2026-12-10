import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro y t h
  unfold Autoprize.PRaftCommitMono5Commit
  apply decide_eq_false
  intro H
  exact (Nat.ne_of_lt h) H.1

#print axioms solution
