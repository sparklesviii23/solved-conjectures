import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro m hm
  change 2 * m / 2 = m ∧ 2 * m - 2 * m / 2 = m ∧
    2 * m / 2 + (2 * m - 2 * m / 2) = 2 * m
  omega

#print axioms solution
