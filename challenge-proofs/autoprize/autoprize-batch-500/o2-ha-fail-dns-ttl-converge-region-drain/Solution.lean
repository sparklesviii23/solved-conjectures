import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih =>
    simpa [Autoprize.PO2HaFailDnsTtlConverge9Drain] using ih

#print axioms solution
