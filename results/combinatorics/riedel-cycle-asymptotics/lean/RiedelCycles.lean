import Lean

/-! Supporting arithmetic and finite executable examples only.
The asymptotic results are proved in the accompanying paper, not here. -/

namespace RiedelCycles

def twiceTriangular (m : Nat) : Nat := m * (m + 1)

/-- Let K = m + d. This is twice the difference t_K - t_m. -/
theorem triangular_split (m d : Nat) :
    twiceTriangular (m + d) =
      twiceTriangular m + (d * m + d * m) + d * (d + 1) := by
  simp only [twiceTriangular, Nat.add_mul, Nat.mul_add, Nat.mul_one,
    Nat.mul_comm m d]
  omega

/-- The remainder inequality behind the coefficient tilt, with
division by 2m cleared. -/
theorem tilt_penalty (m d r : Nat)
    (h : twiceTriangular (m + d) ≤ twiceTriangular m + (r + r)) :
    (d * m + d * m) + d * (d + 1) ≤ r + r := by
  rw [triangular_split] at h
  omega

theorem triangular_step (m : Nat) :
    twiceTriangular (m + 1) = twiceTriangular m + (m + 1) + (m + 1) := by
  rw [triangular_split]
  simp <;> omega

/-- At the maximal triangular cutoff, the one extra cycle fits in
the represented sizes. The argument assumes n = t_K + r. -/
theorem extra_cycle_fits (K r : Nat)
    (h : twiceTriangular K + (r + r) < twiceTriangular (K + 1)) :
    r ≤ K := by
  rw [triangular_step] at h
  omega

def factorial : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * factorial n

/-- All complete positive multiplicity profiles on the specified sizes.
The first coordinate is the standard cycle-index denominator, and the
second is the total number of cycles. The input sizes are positive. -/
def profiles : List Nat → Nat → List (Nat × Nat)
  | [], remaining => if remaining = 0 then [(1, 0)] else []
  | j :: js, remaining =>
    (List.range (remaining / j)).flatMap fun a0 =>
      let a := a0 + 1
      (profiles js (remaining - j * a)).map fun (den, cycles) =>
        (j ^ a * factorial a * den, a + cycles)

def markedCount (n m c : Nat) : Nat :=
  (profiles ((List.range m).map (· + 1)) n).foldl
    (fun count (den, cycles) =>
      if cycles = c then count + factorial n / den else count) 0

/-- Sample coefficients recomputed by the independent Python replay. -/
example : markedCount 8 2 5 = 420 := by decide
example : markedCount 8 2 6 = 210 := by decide
example : markedCount 8 3 4 = 1680 := by decide
example : markedCount 8 3 5 = 1120 := by decide

#print axioms tilt_penalty
#print axioms extra_cycle_fits
end RiedelCycles
