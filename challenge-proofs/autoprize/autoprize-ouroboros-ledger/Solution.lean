import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro k
  induction k with
  | zero => intro n; rfl
  | succ k ih =>
    intro n
    change PW3cTracestateCap9AppendN k (n+1) = n + (k+1)
    rw [ih]
    omega

#print axioms solution
