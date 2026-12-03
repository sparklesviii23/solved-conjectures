import Mathlib

/-!
Elementary special cases of five named conjectures in the Left to Solve catalogue.
This standalone file uses Mathlib only. None of the five full conjectures is assumed.
-/

namespace NamedConjectures

/-- The ordinary Collatz map, with a separate division step after an odd input. -/
def collatz (n : ℕ) := if Even n then n / 2 else 3 * n + 1

private theorem halve_power (k : ℕ) : collatz^[k] (2 ^ k) = 1 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [Function.iterate_succ_apply, pow_succ]
    have h : Even (2 ^ k * 2) := ⟨2 ^ k, by omega⟩
    simpa [collatz, h] using ih

/-- These odd starting values are 1, 5, 21, 85, ... . -/
def oddStart : ℕ → ℕ
  | 0 => 1
  | k + 1 => 4 * oddStart k + 1

theorem collatz_odd_family (k : ℕ) : collatz^[2 * k + 3] (oddStart k) = 1 := by
  have spec (j : ℕ) : 3 * oddStart j + 1 = 2 ^ (2 * j + 2) := by
    induction j with
    | zero => rfl
    | succ j ih =>
      rw [show 2 * (j + 1) + 2 = (2 * j + 2) + 2 by omega, pow_add, ← ih]
      simp [oddStart]; ring
  have hodd : ¬ Even (oddStart k) := by
    cases k with
    | zero => decide
    | succ j => simp [oddStart, Nat.even_iff]; omega
  rw [show 2 * k + 3 = (2 * k + 2) + 1 by omega, Function.iterate_succ_apply]
  rw [show collatz (oddStart k) = 2 ^ (2 * k + 2) by simp [collatz, hodd, spec]]
  exact halve_power _

/-- A three-term Egyptian fraction for every denominator 3 modulo 5. -/
theorem sierpinski_three_mod_five (k : ℕ) :
    let n := 5 * k + 3
    let t := (k + 1) * n
    (5 : ℚ) / n = 1 / ((k : ℚ) + 1) + 1 / (t : ℚ) + 1 / (t : ℚ) := by
  dsimp
  push_cast
  field_simp
  ring

/-- Beyond any threshold, one can also require both Goldbach primes to exceed
it and differ from one another. Bertrand's theorem bounds the sum by 6N. -/
theorem goldbach_large_summands (N : ℕ) (hN : 2 ≤ N) :
    ∃ n p q : ℕ, Even n ∧ 3 * N < n ∧ n ≤ 6 * N ∧
      N < p ∧ p < q ∧ p.Prime ∧ q.Prime ∧ n = p + q := by
  obtain ⟨p, hp, hp₁, hp₂⟩ := Nat.exists_prime_lt_and_le_two_mul N (by omega)
  obtain ⟨q, hq, hq₁, hq₂⟩ := Nat.exists_prime_lt_and_le_two_mul (2 * N) (by omega)
  exact ⟨p + q, p, q, (hp.odd_of_ne_two (by omega)).add_odd (hq.odd_of_ne_two (by omega)),
    by omega, by omega, hp₁, by omega, hp, hq, rfl⟩

/-- Arbitrarily far out there are consecutive squares with a prime strictly between them. -/
theorem legendre_unbounded_intervals (N : ℕ) :
    ∃ n ≥ N, ∃ p : ℕ, n ^ 2 < p ∧ p < (n + 1) ^ 2 ∧ p.Prime := by
  obtain ⟨p, hNp, hp⟩ := Nat.exists_infinite_primes (N * N)
  refine ⟨p.sqrt, Nat.le_sqrt.mpr hNp, p, lt_of_le_of_ne (Nat.sqrt_le' p) ?_,
    Nat.lt_succ_sqrt' p, hp⟩
  intro heq
  exact (Nat.prime_iff.mp hp).not_isSquare ⟨p.sqrt, by simpa [pow_two] using heq.symm⟩

/-- Beal's equation has no positive solution if each exponent is divisible by four.
The exponents can differ. Absorb each quotient into its base and apply FLT for four. -/
theorem beal_four_divides_exponents {a b c x y z : ℕ}
    (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0)
    (hx : 4 ∣ x) (hy : 4 ∣ y) (hz : 4 ∣ z) : a ^ x + b ^ y ≠ c ^ z := by
  obtain ⟨i, rfl⟩ := hx
  obtain ⟨j, rfl⟩ := hy
  obtain ⟨k, rfl⟩ := hz
  simpa only [← pow_mul, Nat.mul_comm i 4, Nat.mul_comm j 4, Nat.mul_comm k 4] using
    fermatLastTheoremFour (a ^ i) (b ^ j) (c ^ k)
      (pow_ne_zero _ ha) (pow_ne_zero _ hb) (pow_ne_zero _ hc)

end NamedConjectures
