import Mathlib

namespace DescentChecks

/-- Cube coefficients in either quadratic order used in the descent. -/
theorem quadratic_cube {R : Type*} [CommRing R] (m n w d : R) (hw : w^2 = -d) :
    (m+n*w)^3 = m*(m^2-3*d*n^2) + n*(3*m^2-d*n^2)*w := by
  linear_combination (3*m*n^2+n^3*w)*hw

/-- Final obstruction after the imaginary coefficient forces d n² = 2^k. -/
theorem signed_obstruction {m : ℤ} {k : ℕ} (hm : Odd m) (hk : 3 ≤ k) :
    3*m^2 - (2:ℤ)^k ≠ 1 ∧ 3*m^2 - (2:ℤ)^k ≠ -1 := by
  obtain ⟨a, rfl⟩ := hm
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hk
  rw [pow_add]
  have square : (2*a+1)^2 = 4*a*(a+1)+1 := by ring
  have h : 2 ∣ a*(a+1) := by
    rcases Int.even_or_odd a with ⟨b, hb⟩ | ⟨b, hb⟩
    · exact ⟨b*(a+1), by rw [hb]; ring⟩
    · exact ⟨a*(b+1), by rw [hb]; ring⟩
  obtain ⟨b, hb⟩ := h
  have hs : (2*a+1)^2 = 8*b+1 := by linarith only [square, hb, show 4*a*(a+1) = 4*(a*(a+1)) by ring]
  rw [hs]
  constructor <;> omega

/-- The integer recurrence used to form fourth powers in the pure cubic field. -/
theorem cubic_square {R : Type*} [CommRing R] (a b c r : R) (hr : r^3=2) :
    (a+b*r+c*r^2)^2 =
      (a^2+4*b*c) + (2*a*b+2*c^2)*r + (b^2+2*a*c)*r^2 := by
  linear_combination (2*b*c+c^2*r)*hr

theorem unit_step {R : Type*} [CommRing R] (a b c r : R) (hr : r^3=2) :
    (r-1)*(a+b*r+c*r^2) = (2*c-a)+(a-b)*r+(b-c)*r^2 := by
  linear_combination c*hr

end DescentChecks

#print axioms DescentChecks.quadratic_cube
#print axioms DescentChecks.signed_obstruction
#print axioms DescentChecks.cubic_square
#print axioms DescentChecks.unit_step

namespace DescentChecks

abbrev Coeff := ZMod 4 × ZMod 4 × ZMod 4

def squareCoeff (v : Coeff) : Coeff :=
  let (a,b,c) := v
  (a^2+4*b*c, 2*a*b+2*c^2, b^2+2*a*c)

def timesUnit (v : Coeff) : Coeff :=
  let (a,b,c) := v
  (2*c-a, a-b, b-c)

/-- All four unit twists, with every possible coefficient triple modulo 4. -/
theorem quartic_twists_mod_four :
    ∀ (i : Fin 4) (a b c : ZMod 4),
      let v := (timesUnit^[i.val]) (squareCoeff (squareCoeff (a,b,c)))
      ¬ (v.2.1 = 0 ∧ v.2.2 = -2 ∧ (v.1 = 1 ∨ v.1 = 3)) := by
  set_option maxRecDepth 8192 in
    decide

end DescentChecks

#print axioms DescentChecks.quartic_twists_mod_four

namespace DescentChecks

private def allowed31 (i : Fin 5) (a c : ZMod 31) : Bool :=
  decide (∃ v : Fin 31, (a-1)^i.val * (v.val : ZMod 31)^5 = c-4*a)

theorem twist_at_31 : ∀ (i : Fin 5) (c : ZMod 31),
    allowed31 i 4 c → allowed31 i 7 c → allowed31 i 20 c → i.val = 3 ∧ c = 27 := by
  set_option maxRecDepth 16384 in
    set_option maxHeartbeats 2000000 in
      decide

/-- The coordinates of g⁵ via the multinomial expansion, reduced by α³=2. -/
private def fifthCoeff (a b c : ℕ) (d : ℕ) : ZMod 25 :=
  ∑ j ∈ Finset.range 6, ∑ k ∈ Finset.range (6-j),
    if (j+2*k)%3 = d then
      ((Nat.choose 5 j * Nat.choose (5-j) k * a^(5-j-k) * b^j * c^k *
        2^((j+2*k)/3) : ℕ) : ZMod 25)
    else 0

private def failsAt25 (a b c : Fin 5) : Bool :=
  let h := fifthCoeff a.val b.val c.val
  -- Multiply by 1+3α−3α², using α³=2, then compare the last two coefficients.
  !(h 1 + 3*h 0 - 6*h 2 == -4 && h 2 + 3*h 1 - 3*h 0 == 0)

theorem twist_three_at_25 : ∀ a b c : Fin 5, failsAt25 a b c = true := by
  set_option maxRecDepth 16384 in
    set_option maxHeartbeats 4000000 in
      decide

end DescentChecks

#print axioms DescentChecks.twist_at_31
#print axioms DescentChecks.twist_three_at_25
