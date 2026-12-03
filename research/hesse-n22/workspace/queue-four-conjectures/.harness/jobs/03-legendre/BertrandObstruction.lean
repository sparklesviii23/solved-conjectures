import Mathlib

namespace LegendreResearch.BertrandObstruction

def model (a : ℕ) : Prop :=
  (a.Prime ∧ a ≤ 72) ∨ ∃ k : ℕ, a = (2*k + 1)^2 + 2

theorem hits_short_interval (x : ℕ) (hx : 1 ≤ x) :
    ∃ a, model a ∧ x < a ∧ a ≤ 2*x ∧ (36 ≤ x → a ≤ x + 4*x.sqrt + 6) := by
  by_cases small : x < 36
  · obtain ⟨a, ha, hxa, hax⟩ := Nat.exists_prime_lt_and_le_two_mul x (by omega)
    exact ⟨a, Or.inl ⟨ha, by omega⟩, hxa, hax, by omega⟩
  · let s := x.sqrt
    have hs : 6 ≤ s := Nat.le_sqrt'.2 (by omega : 6^2 ≤ x)
    have hsx : s^2 ≤ x := Nat.sqrt_le' x
    have hxnext : x < (s+1)^2 := Nat.lt_succ_sqrt' x
    let k := (s+1)/2
    have hlo : s+1 ≤ 2*k+1 := by dsimp [k]; omega
    have hhi : 2*k+1 ≤ s+2 := by dsimp [k]; omega
    refine ⟨(2*k+1)^2+2, Or.inr ⟨k, rfl⟩, ?_, ?_, ?_⟩
    · have h := Nat.pow_le_pow_left hlo 2
      omega
    · have h := Nat.pow_le_pow_left hhi 2
      nlinarith [Nat.mul_le_mul hs hs, Nat.mul_le_mul_right s hs]

    · intro _
      change (2*k+1)^2+2 ≤ x+4*s+6
      nlinarith [Nat.pow_le_pow_left hhi 2]

theorem hits_double (x : ℕ) (hx : 1 ≤ x) :
    ∃ a, model a ∧ x < a ∧ a ≤ 2*x := by
  obtain ⟨a, ha, hlo, hhi, _⟩ := hits_short_interval x hx
  exact ⟨a, ha, hlo, hhi⟩

theorem misses_even {n : ℕ} (hn : 10 ≤ n) (he : Even n) :
    ¬ ∃ a, model a ∧ n^2 < a ∧ a < (n+1)^2 := by
  obtain ⟨b, rfl⟩ := he
  rintro ⟨a, h, hlo, hhi⟩
  rcases h with ⟨_, hsmall⟩ | ⟨k, rfl⟩
  · nlinarith [Nat.pow_le_pow_left hn 2]
  · by_cases hk : k < b
    · have hs := Nat.pow_le_pow_left (show 2*k+1+1 ≤ b+b by omega) 2
      nlinarith
    · have hs := Nat.pow_le_pow_left (show b+b+1 ≤ 2*k+1 by omega) 2
      omega

#print axioms hits_short_interval
#print axioms hits_double
#print axioms misses_even

end LegendreResearch.BertrandObstruction
