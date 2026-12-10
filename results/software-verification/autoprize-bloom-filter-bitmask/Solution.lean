import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro bits mask
  unfold Autoprize.PBtreeLatchCrab6Query Autoprize.PBtreeLatchCrab6Insert
  apply decide_eq_true
  apply Nat.eq_of_testBit_eq
  intro n
  simp only [Nat.testBit_and, Nat.testBit_or]
  cases bits.testBit n <;> cases mask.testBit n <;> rfl

#print axioms solution
