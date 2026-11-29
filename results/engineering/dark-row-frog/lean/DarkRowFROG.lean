import Mathlib

/-!
Algebraic support for the exact aperiodic SHG FROG paper.
This is not an end-to-end formalization of the reconstruction theorem.
-/

namespace DarkRowFROG

/-- The two outer summands after splitting into a gate scale and its inverse.
The statement is written with the nonzero scale already cleared. -/
theorem twoTermChoice {K : Type*} [Field K] {a b z : K}
    (h : a * z ^ 2 + b = (a + b) * z) :
    z = 1 ∨ a * z = b := by
  have hf : (z - 1) * (a * z - b) = 0 := by
    calc
      (z - 1) * (a * z - b) = (a * z ^ 2 + b) - (a + b) * z := by ring
      _ = 0 := sub_eq_zero.mpr h
  rcases mul_eq_zero.mp hf with hz | hz
  · exact Or.inl (sub_eq_zero.mp hz)
  · exact Or.inr (sub_eq_zero.mp hz)

/-- After removing the center, a three-summand coefficient reduces
to the same binary algebraic choice. -/
theorem threeTermChoice {K : Type*} [Field K] {a b c z : K}
    (h : a * z ^ 2 + c * z + b = (a + c + b) * z) :
    z = 1 ∨ a * z = b := by
  apply twoTermChoice
  calc
    a * z ^ 2 + b = (a * z ^ 2 + c * z + b) - c * z := by ring
    _ = (a + b) * z := by rw [h]; ring

/-- An alternating phase across adjacent pulse samples multiplies
each SHG gate by a delay-dependent sign, independent of the sample index. -/
theorem alternatingGate (j m : ℕ) (a b : ℤ) :
    ((-1 : ℤ) ^ j * a) * ((-1 : ℤ) ^ (j + m) * b) =
      (-1 : ℤ) ^ m * (a * b) := by
  rw [pow_add]
  have hs : (-1 : ℤ) ^ j * (-1 : ℤ) ^ j = 1 := by
    rw [← mul_pow]
    norm_num
  calc
    ((-1 : ℤ) ^ j * a) * (((-1 : ℤ) ^ j * (-1 : ℤ) ^ m) * b) =
        ((-1 : ℤ) ^ j * (-1 : ℤ) ^ j) * ((-1 : ℤ) ^ m * (a * b)) := by ring
    _ = (-1 : ℤ) ^ m * (a * b) := by rw [hs, one_mul]

#print axioms twoTermChoice
#print axioms threeTermChoice
#print axioms alternatingGate

end DarkRowFROG
