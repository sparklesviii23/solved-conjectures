import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro cur inc nxt h
  simp only [Autoprize.PRlSlidingWindow1UpdateWin] at h
  split at h
  · simp only [Option.some.injEq] at h
    omega
  · contradiction

#print axioms solution
