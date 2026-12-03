import claim

namespace SignatureReduction

def Reduced (d : ℕ) : Prop := d = 4 ∨ (d.Prime ∧ 2 < d)

/-- The multiplier is positive even at the smallest allowed exponent. -/
theorem splitExponent {n : ℕ} (hn : 2 < n) :
    ∃ d k : ℕ, Reduced d ∧ 0 < k ∧ n = k * d := by
  by_cases h4 : 4 ∣ n
  · obtain ⟨k, hk⟩ := h4
    exact ⟨4, k, Or.inl rfl, by omega, by omega⟩
  by_cases h2 : 2 ∣ n
  · obtain ⟨m, hm⟩ := h2
    obtain ⟨p, hp, j, hj⟩ := Nat.exists_prime_and_dvd (n := m) (by omega)
    have hne : p ≠ 2 := by
      intro h
      subst p
      omega
    exact ⟨p, 2*j, Or.inr ⟨hp, by have := hp.two_le; omega⟩,
      by
        by_contra! h
        have hj0 : j = 0 := by omega
        subst j
        simp at hj
        omega,
      by rw [hm, hj]; ring⟩
  · obtain ⟨p, hp, j, hj⟩ := Nat.exists_prime_and_dvd (n := n) (by omega)
    have hne : p ≠ 2 := by rintro rfl; omega
    exact ⟨p, j, Or.inr ⟨hp, by have := hp.two_le; omega⟩,
      by
        by_contra! h
        have hj0 : j = 0 := by omega
        subst j
        simp at hj
        omega,
      by rw [hj, Nat.mul_comm]⟩

theorem rebase {a n : ℕ} (hn : 2 < n) :
    ∃ b d : ℕ, Reduced d ∧ b^d = a^n ∧
      (∀ p : ℕ, p.Prime → (p ∣ b ↔ p ∣ a)) := by
  obtain ⟨d, k, hd, hk, rfl⟩ := splitExponent hn
  exact ⟨a^k, d, hd, (pow_mul a k d).symm, fun p hp =>
    ⟨hp.dvd_of_dvd_pow, fun h => h.trans (dvd_pow_self a hk.ne')⟩⟩

theorem Reduced.gt_two {d : ℕ} (h : Reduced d) : 2 < d := by
  rcases h with rfl | ⟨_, h⟩ <;> omega

def NoReducedSolution : Prop :=
  ∀ {a b c i j r : ℕ}, a ≠ 0 → b ≠ 0 → c ≠ 0 → a.Coprime b →
    Reduced i → Reduced j → Reduced r → a^i + b^j ≠ c^r

theorem gcdPrime {a b c p : ℕ} :
    p ∣ Finset.gcd {a,b,c} id ↔ p ∣ a ∧ p ∣ b ∧ p ∣ c := by
  rw [Finset.dvd_gcd_iff]
  simp

theorem fixed_iff_reduced : Conjecture ↔ NoReducedSolution := by
  constructor
  · intro h a b c i j r ha hb hc hab hi hj hr eq
    have hg := h ha hb hc hi.gt_two hj.gt_two hr.gt_two eq
    obtain ⟨p, hp, hd⟩ := Nat.exists_prime_and_dvd (by omega :
      Finset.gcd {a,b,c} id ≠ 1)
    obtain ⟨pa, pb, _⟩ := gcdPrime.mp hd
    exact (Nat.Prime.not_coprime_iff_dvd.mpr ⟨p, hp, pa, pb⟩) hab
  · intro h a b c i j r ha hb hc hi hj hr eq
    by_contra! hg
    have hab : a.Coprime b := by
      by_contra hcop
      obtain ⟨p, hp, pa, pb⟩ := Nat.Prime.not_coprime_iff_dvd.mp hcop
      have pd : p ∣ c^r := eq ▸ dvd_add
        (pa.trans (dvd_pow_self a (by omega : i ≠ 0)))
        (pb.trans (dvd_pow_self b (by omega : j ≠ 0)))
      have hd := gcdPrime.mpr ⟨pa, pb, hp.dvd_of_dvd_pow pd⟩
      have gn : Finset.gcd {a,b,c} id ≠ 0 := by
        intro e
        have hh : Finset.gcd {a,b,c} id ∣ a := Finset.gcd_dvd (by simp : a ∈ ({a,b,c} : Finset ℕ))
        simp_all
      have := Nat.le_of_dvd (Nat.pos_of_ne_zero gn) hd
      have := hp.two_le
      omega
    obtain ⟨u, I, hI, eu, pu⟩ := rebase (a := a) hi
    obtain ⟨v, J, hJ, ev, pv⟩ := rebase (a := b) hj
    obtain ⟨w, R, hR, ew, _⟩ := rebase (a := c) hr
    have nonzero {u a I i : ℕ} (ha : a ≠ 0) (hI : Reduced I)
        (e : u^I = a^i) : u ≠ 0 := by
      rintro rfl
      rw [zero_pow (by have := hI.gt_two; omega)] at e
      exact (pow_ne_zero _ ha) e.symm
    apply h (nonzero ha hI eu) (nonzero hb hJ ev) (nonzero hc hR ew) _ hI hJ hR
    · simpa only [eu, ev, ew] using eq
    · by_contra huv
      obtain ⟨p, hp, hu, hv⟩ := Nat.Prime.not_coprime_iff_dvd.mp huv
      exact (Nat.Prime.not_coprime_iff_dvd.mpr
        ⟨p, hp, (pu p hp).mp hu, (pv p hp).mp hv⟩) hab

end SignatureReduction

#print axioms SignatureReduction.fixed_iff_reduced
