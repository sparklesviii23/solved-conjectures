import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro s ok
  cases ok <;> simp [PHealthReadyLatch7Record] <;> omega

#print axioms solution
