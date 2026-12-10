import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro f n
  change f.sent + min f.rem n + (f.rem - min f.rem n) = f.sent + f.rem
  have h := Nat.min_le_left f.rem n
  omega

#print axioms solution
