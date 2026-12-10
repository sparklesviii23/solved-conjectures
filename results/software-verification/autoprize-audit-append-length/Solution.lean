import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro k
  induction k with
  | zero => intro len; simp [Autoprize.PHealthReadyLatch9AppendN]
  | succ k ih =>
    intro len
    change Autoprize.PHealthReadyLatch9AppendN k (len+1) = len + (k+1)
    rw [ih]
    omega

#print axioms solution
