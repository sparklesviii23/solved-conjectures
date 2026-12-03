import Mathlib

namespace FourConjectureAttempts

/-- No fixed bound on the smaller Goldbach prime can cover every even number. -/
theorem goldbach_small_prime_obstruction (B : ℕ) :
    ∃ n : ℕ, 2 * B + 2 < n ∧ Even n ∧
      ∀ p q : ℕ, p.Prime → p ≤ B → p + q = n → ¬ q.Prime := by
  let f := B.factorial
  let n := 2 * ((B + 2) * f)
  have hf : 0 < f := Nat.factorial_pos _
  have hn : 2 * B + 2 < n := by dsimp [n]; nlinarith
  refine ⟨n, hn, ⟨(B + 2) * f, by dsimp [n]; omega⟩, ?_⟩
  intro p q hp hB he
  have hd : p ∣ n := (Nat.dvd_factorial hp.pos hB).trans
    ((dvd_mul_left f (B + 2)).trans (dvd_mul_left ((B + 2) * f) 2))
  rw [← he] at hd
  exact Nat.not_prime_of_dvd_of_lt ((Nat.dvd_add_iff_right (dvd_refl p)).mpr hd)
    hp.two_le (by omega)

/-- For arbitrarily large n, none of the first B integers above n² is prime. -/
theorem legendre_fixed_offsets_fail (B L : ℕ) :
    ∃ n > L, ∀ j : ℕ, 0 < j → j ≤ B → ¬ (n ^ 2 + j).Prime := by
  let m := (max B (L + 2)).factorial
  have hm : L + 2 ≤ m := (le_max_right B (L + 2)).trans (Nat.self_le_factorial _)
  let n := m * (m ^ 2 + 2)
  have hn : m < n := by dsimp [n]; nlinarith [Nat.zero_le (m ^ 3)]
  refine ⟨n, by omega, ?_⟩
  intro j hj hB
  by_cases h : j = 1
  · subst j
    apply Nat.not_prime_of_dvd_of_lt (m := m ^ 2 + 1)
    · exact ⟨m ^ 4 + 3 * m ^ 2 + 1, by dsimp [n]; ring⟩
    · nlinarith
    · nlinarith [Nat.pow_lt_pow_left hn (by decide : 2 ≠ 0)]
  · have hd : j ∣ m := Nat.dvd_factorial hj (hB.trans (le_max_left _ _))
    have hd' : j ∣ n := hd.trans (dvd_mul_right m _)
    apply Nat.not_prime_of_dvd_of_lt (dvd_add (hd'.trans (dvd_pow_self n (by decide : 2 ≠ 0))) (dvd_refl j)) (by omega)
    have : 0 < n ^ 2 := pow_pos (by omega) _
    omega

/-- Two remaining Egyptian fractions are equivalent to a divisor-pair equation.
For the 5/n problem, choose the first denominator x, then set R=5x-n and D=nx. -/
theorem egyptian_divisor_pair (R D y z : ℚ) (hR : 0 < R)
    (hD : 0 < D) (hy : 0 < y) (hz : 0 < z) :
    R / D = 1 / y + 1 / z ↔ (R * y - D) * (R * z - D) = D ^ 2 := by
  have fac : (R * y - D) * (R * z - D) - D ^ 2 =
      R * (R * y * z - D * (y + z)) := by ring
  constructor
  · intro h
    field_simp at h
    have eq : R * y * z - D * (y + z) = 0 := by linarith only [h]
    linarith only [fac, show R * (R * y * z - D * (y + z)) = 0 by rw [eq, mul_zero]]
  · intro h
    have zero : R * (R * y * z - D * (y + z)) = 0 := by linarith only [fac, h]
    have eq := (mul_eq_zero.mp zero).resolve_left hR.ne'
    field_simp
    linarith only [eq]

/-- A divisor-pair certificate for an entire progression in the class 1 modulo 5.
With x = (n+14)/5 and L = nx/5, the identity 14T = L+5 splits 14/(nx). -/
theorem sierpinski_progression (k : ℕ) :
    let n := 350 * k + 211
    let x := 70 * k + 45
    let L := n * (14 * k + 9)
    let T := 350 * k^2 + 436 * k + 136
    (5 : ℚ) / n = 1 / (x : ℚ) + 1 / ((5 * T : ℕ) : ℚ) + 1 / ((L * T : ℕ) : ℚ) := by
  dsimp
  push_cast
  field_simp
  ring

/-- For every modulus and positive exponents, there are coprime positive bases
above one that satisfy the Beal equation modulo that modulus. -/
theorem beal_modular_candidates (M x y z : ℕ) (hM : 1 < M) (hy : 0 < y) :
    ∃ a b c : ℕ, 1 < a ∧ 1 < b ∧ 1 < c ∧ a.Coprime b ∧
      (a ^ x + b ^ y : ℕ) ≡ c ^ z [MOD M] := by
  refine ⟨M + 1, M, 2 * M + 1, by omega, hM, by omega, ?_, ?_⟩
  · simp
  · have ha : M + 1 ≡ 1 [MOD M] := by simp [Nat.ModEq]
    have hb : M ≡ 0 [MOD M] := by simp [Nat.ModEq]
    have hc : 2 * M + 1 ≡ 1 [MOD M] := by simp [Nat.ModEq, Nat.add_mod]
    simpa [zero_pow hy.ne'] using ((ha.pow x).add (hb.pow y)).trans
      (show 1 ^ x + 0 ^ y ≡ (2 * M + 1) ^ z [MOD M] by simpa [zero_pow hy.ne'] using (hc.pow z).symm)

/-- A mixed-exponent exclusion. Two odd bases with even exponents cannot
sum to any single power with exponent at least two. -/
theorem beal_two_odd_squares {a b : ℕ} (ha : Odd a) (hb : Odd b)
    (c i j t : ℕ) : a ^ (2 * i) + b ^ (2 * j) ≠ c ^ (t + 2) := by
  intro he
  rw [Nat.mul_comm 2 i, Nat.mul_comm 2 j, pow_mul, pow_mul] at he
  obtain ⟨u, hu⟩ := ha.pow (n := i)
  obtain ⟨v, hv⟩ := hb.pow (n := j)
  rw [hu, hv] at he
  rcases Nat.even_or_odd c with ⟨w, hw⟩ | hc
  · rw [pow_add, hw] at he
    have h : 4 * (u ^ 2 + u + v ^ 2 + v) + 2 = 4 * ((w + w) ^ t * w ^ 2) := by
      nlinarith only [he]
    omega
  · obtain ⟨w, hw⟩ := hc.pow (n := t + 2)
    rw [hw] at he
    have h : 2 * (2*u^2 + 2*u + 2*v^2 + 2*v + 1) = 2*w + 1 := by
      nlinarith only [he]
    omega

end FourConjectureAttempts
