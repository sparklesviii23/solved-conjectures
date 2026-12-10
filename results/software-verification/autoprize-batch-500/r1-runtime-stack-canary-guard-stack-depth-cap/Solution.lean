import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro u f u' h
  unfold PStackCanaryGuard7AllocFrame at h
  split at h
  · cases h
    omega
  · contradiction

#print axioms solution
