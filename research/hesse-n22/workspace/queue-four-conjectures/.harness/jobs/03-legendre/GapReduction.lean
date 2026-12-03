import Mathlib

namespace LegendreResearch

/-- The proposition in claim.lean, with the same open endpoints and domain. -/
def SquareIntervals : Prop :=
  ∀ n ≥ 1, ∃ p ∈ Set.Ioo (n ^ 2) ((n + 1) ^ 2), Nat.Prime p

def Consecutive (p q : ℕ) : Prop :=
  p.Prime ∧ q.Prime ∧ p < q ∧ ∀ r, r.Prime → p < r → q ≤ r

theorem gap_criterion : SquareIntervals ↔
    ∀ p q, Consecutive p q → q < (p.sqrt + 2) ^ 2 := by
  constructor
  · intro h p q hpair
    obtain ⟨r, ⟨hrlo, hrhi⟩, hr⟩ := h (p.sqrt + 1) (by omega)
    have hpr := (Nat.lt_succ_sqrt' p).trans hrlo
    exact (hpair.2.2.2 r hr hpr).trans_lt hrhi
  · intro h n hn
    by_cases h1 : n = 1
    · subst n
      exact ⟨2, by decide, Nat.prime_two⟩
    have hn2 : 2 ≤ n := by omega
    let p := Nat.findGreatest Nat.Prime (n ^ 2)
    have hp : p.Prime := Nat.findGreatest_spec (by nlinarith : 2 ≤ n ^ 2) Nat.prime_two
    have hple : p ≤ n ^ 2 := Nat.findGreatest_le _
    have hplt : p < n ^ 2 := lt_of_le_of_ne hple fun he =>
      (Nat.prime_iff.mp hp).not_isSquare ⟨n, by simpa [pow_two] using he⟩
    have hex := Nat.exists_infinite_primes (n ^ 2 + 1)
    let q := Nat.find hex
    obtain ⟨hql, hq⟩ := Nat.find_spec hex
    change n ^ 2 + 1 ≤ q at hql
    change q.Prime at hq
    have adjacent : Consecutive p q := by
      refine ⟨hp, hq, by omega, ?_⟩
      intro r hr hpr
      by_cases hle : r ≤ n ^ 2
      · exact False.elim (hpr.not_ge (Nat.le_findGreatest hle hr))
      · exact Nat.find_min' hex ⟨by omega, hr⟩
    have hs := Nat.sqrt_lt'.2 hplt
    have hu := h p q adjacent
    exact ⟨q, ⟨by omega, hu.trans_le (Nat.pow_le_pow_left (by omega) 2)⟩, hq⟩

/-- A gap that skips a square interval must exceed this explicit cutoff.
Both prime endpoints differ from the squares adjacent to the missed interval. -/
theorem skipped_interval_cutoff {p q : ℕ} (hq : q.Prime)
    (hskip : (p.sqrt + 2) ^ 2 ≤ q) : p + 2 * p.sqrt + 5 ≤ q := by
  have hne : q ≠ (p.sqrt + 2) ^ 2 := fun he =>
    (Nat.prime_iff.mp hq).not_isSquare ⟨_, by simpa [pow_two] using he⟩
  have hp := Nat.lt_succ_sqrt' p
  have hlt := lt_of_le_of_ne hskip (Ne.symm hne)
  nlinarith

#print axioms gap_criterion
#print axioms skipped_interval_cutoff

end LegendreResearch
