import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro sz
  unfold PHealthReadyLatch4Align
  omega

#print axioms solution
