import Std
namespace Henon

/- For M = a/b, the compactness inequality implies 7a ≤ 10b.
   The real-variable proof uses the same factorization. -/
theorem compactBound (a b : Nat) (hb : 0 < b)
    (h : 14*a*a ≤ 10*b*b + 13*a*b) : 7*a ≤ 10*b := by
  apply Classical.byContradiction
  intro hn
  have t := Nat.mul_lt_mul_of_pos_right (show 10*b < 7*a by omega)
    (show 0 < 2*a + b by omega)
  grind

/-- After clearing denominators the row difference is its midpoint linearization. -/
theorem rowDifference (s t u v a b : Int) :
    (14*s*s + 10*u - 3*a - 10) - (14*t*t + 10*v - 3*b - 10)
      = 14*(s+t)*(s-t) + 10*(u-v) - 3*(a-b) := by
  grind

theorem periods : ∀ k : Fin 38, k.val ∣ 37 → k.val = 1 ∨ k.val = 37 := by
  decide +kernel

/-- Apply the orbit-size formula to the certified representatives. -/
theorem census (strict fixed : Nat) (hs : strict = 799372) (hf : fixed = 2) :
    37*strict + fixed = 29576766 := by omega

end Henon
#print axioms Henon.compactBound
#print axioms Henon.rowDifference
#print axioms Henon.periods
#print axioms Henon.census
