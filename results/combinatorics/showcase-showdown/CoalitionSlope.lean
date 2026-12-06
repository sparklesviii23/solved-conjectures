import Std
namespace ShowcaseAllN

/-- Algebraic part only: the two own-threshold terms cancel at indifference.
    The integral, exponential and derivative are supplied by the README proof. -/
theorem derivative_negative (a m h I J : Int)
    (ha : 0 < a) (hm : 0 < m) (hj : 0 < J) (hind : I = h) :
    a * I - a * h - (m * a * a * J) < 0 := by
  rw [hind, Int.sub_self, Int.zero_sub]
  have p := Int.mul_pos (Int.mul_pos (Int.mul_pos hm ha) ha) hj
  omega

#print axioms derivative_negative
end ShowcaseAllN
