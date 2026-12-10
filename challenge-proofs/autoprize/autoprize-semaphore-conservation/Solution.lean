import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro s
  constructor
  · by_cases h : 0 < s.avail <;>
      simp only [Autoprize.PMpscQueueFifo6Acquire, h, ite_true, ite_false] <;> omega
  · by_cases h : 0 < s.inUse <;>
      simp only [Autoprize.PMpscQueueFifo6Release, h, ite_true, ite_false] <;> omega

#print axioms solution
