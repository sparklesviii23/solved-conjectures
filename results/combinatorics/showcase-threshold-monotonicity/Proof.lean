import Std
namespace ShowcaseThresholds

/-- Division-free comparison of the normalized ordinary CDF increments:
    the earlier threshold has a larger numerator and smaller denominator.
    Natural numbers model a common integer scaling of the comparison. -/
theorem ratio_strict (u v d e : Nat) (hu : v < u) (hd : 0 < d)
    (hde : d ≤ e) : v * d < u * e :=
  Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right hu hd)
    (Nat.mul_le_mul_left u hde)

/-- The normalized privileged tail ratio has a numerator proportional to
    exp(x) and a positive denominator that decreases with x. -/
theorem ratio_nondecreasing (u v d e : Nat) (hu : u ≤ v) (hd : e ≤ d) :
    u * e ≤ v * d :=
  Nat.le_trans (Nat.mul_le_mul_right e hu) (Nat.mul_le_mul_left v hd)

#print axioms ratio_strict
#print axioms ratio_nondecreasing
end ShowcaseThresholds
