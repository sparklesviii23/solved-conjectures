import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro cur inc nxt h
  unfold Autoprize.PRlDrrDeficit1UpdateWin at h
  split at h
  · rename_i hc
    injection h with he
    subst nxt
    omega
  · contradiction

#print axioms solution
