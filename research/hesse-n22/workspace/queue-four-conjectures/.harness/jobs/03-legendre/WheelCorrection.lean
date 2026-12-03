import Mathlib

namespace LegendreResearch.Wheel

/-- All integers in a cofactor row, including its composite entries. -/
def Row (n p q : ℕ) : Prop :=
  p.Prime ∧ n/2 < p ∧ p ≤ n ∧ n^2 < p*q ∧ p*q < (n+1)^2

theorem cofactor_range {n p q : ℕ} (h : Row n p q) :
    n < q ∧ q ≤ 2*n+1 := by
  obtain ⟨_, hhalf, hpn, hlo, hhi⟩ := h
  constructor
  · by_contra! hq
    nlinarith [Nat.mul_le_mul hpn hq]
  · by_contra! hq
    have h := Nat.mul_le_mul (show n+1 ≤ 2*p by omega) (show 2*(n+1) ≤ q by omega)
    nlinarith

theorem adaptive_test {n p q : ℕ} (hn : 10 ≤ n) (h : Row n p q) :
    q.Prime ↔ (2*n+1).sqrt < q.minFac := by
  obtain ⟨hlo,hhi⟩ := cofactor_range h
  constructor
  · intro hq
    rw [hq.minFac_eq, Nat.sqrt_lt']
    nlinarith [Nat.pow_le_pow_left (show n+1 ≤ q by omega) 2, Nat.pow_le_pow_left hn 2]
  · intro hs
    by_contra hc
    have hb := (Nat.minFac_sq_le_self (by omega : 0 < q) hc).trans hhi
    exact hs.not_ge (Nat.le_sqrt'.mpr hb)

/-- For every fixed positive modulus there are arbitrarily late composite
cofactors in the eligible rows which pass the coprimality test. -/
theorem fixed_modulus_overcounts (M B : ℕ) (hM : 0 < M) :
    ∃ n p q : ℕ, B ≤ n ∧ 10 ≤ n ∧ Row n p q ∧ q.Coprime M ∧ n.sqrt < q.minFac ∧ ¬q.Prime := by
  obtain ⟨r, hrbig, hr⟩ := Nat.exists_infinite_primes (B + M + 10)
  let q := r^2
  have hrg : r < q/2 := by
    dsimp [q]
    have := Nat.mul_le_mul_right r (show 4 ≤ r by omega)
    rw [pow_two]
    omega
  obtain ⟨p,hp,hpmin,hpmax⟩ := Nat.exists_prime_lt_and_le_two_mul (q/2) (by omega)
  have hpr : r < p := by omega
  have hpq : p ≤ q := by omega
  have hqp : q < 2*p := by omega
  let n := (p*q).sqrt
  have hpn : p ≤ n := Nat.le_sqrt'.mpr (by nlinarith [Nat.mul_le_mul_left p hpq])
  have hlt : n < 2*p := Nat.sqrt_lt'.mpr (by nlinarith [Nat.mul_le_mul_left p hqp.le, hp.pos])
  have hns : n^2 ≠ p*q := by
    intro he
    have hd : p ∣ n := hp.dvd_of_dvd_pow (he ▸ dvd_mul_right p q)
    obtain ⟨k,hk⟩ := hd
    have heq : p*(p*k^2) = p*q := by rw [← he,hk]; ring
    have hdiv : p ∣ q := ⟨k^2,(Nat.eq_of_mul_eq_mul_left hp.pos heq).symm⟩
    have hdivr : p ∣ r := hp.dvd_of_dvd_pow (show p ∣ r^2 from hdiv)
    exact hpr.not_ge (Nat.le_of_dvd hr.pos hdivr)
  have hcop : r.Coprime M := hr.coprime_iff_not_dvd.mpr fun hd =>
    (show M < r by omega).not_ge (Nat.le_of_dvd hM hd)
  have hrow : Row n p q :=
    ⟨hp,by omega,hpn,lt_of_le_of_ne (Nat.sqrt_le' _) hns,Nat.lt_succ_sqrt' _⟩
  have hfac : q.minFac = r := by
    have hf := Nat.minFac_prime (n := q) (by omega)
    have hd := hf.dvd_of_dvd_pow (show q.minFac ∣ r^2 from Nat.minFac_dvd q)
    exact (Nat.prime_dvd_prime_iff_eq hf hr).mp hd
  exact ⟨n,p,q,by omega,by omega,hrow,hcop.pow_left 2,
    hfac.symm ▸ Nat.sqrt_lt'.mpr (show n < r^2 from (cofactor_range hrow).1), fun hq => (Nat.prime_iff.mp hq).not_isSquare ⟨r, pow_two r⟩⟩

theorem example_at_25 : Row 25 13 49 ∧ Nat.Coprime 49 30 ∧ ¬Nat.Prime 49 := by
  unfold Row
  decide

#print axioms example_at_25
#print axioms adaptive_test
#print axioms fixed_modulus_overcounts

end LegendreResearch.Wheel
