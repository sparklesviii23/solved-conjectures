import Spec
import Std

open Autoprize

private theorem collapse (b x y z : Nat) :
    PE2eAuditChainEnd3Rem b x y z = b - (x+y+z) := by
  unfold PE2eAuditChainEnd3Rem
  omega

theorem solution : Autoprize.Statement := by
  intro b x y z
  rw [collapse]
  exact Nat.sub_le ..

#print axioms solution
