/-- Build the local interface from the height-one deletion sieve, including the
possible first occupied tuning-window point on the right. No primality is used. -/
theorem OddWindowGap.of_deletions {p σ τ : ℕ}
    (hp : 1 ≤ p) (hs : Odd σ) (ht : Odd τ) (hst : σ < τ)
    (hcap : 6 * τ ≤ 2 ^ p + 2)
    (hcovered : ∀ {s}, Odd s → σ < s → s < τ →
      ∃ b j, IsWin p b j ∧ Del p b j s)
    (hleft : ∀ {b j}, IsWin p b j → ¬ Del p b j σ)
    (hright : ∀ {b j}, IsWin p b j → Del p b j τ →
      τ < b * 2 ^ (p - j) ∧ p ≤ 2 * (p - j) ∧
      ∀ s, σ < s → s < τ → ¬ Del p b j s) : OddWindowGap p σ τ := by
  have hN : 2 ≤ 2 ^ p := two_le_two_pow hp
  refine ⟨hs, ht, hst, by omega, ?_, ?_, ?_, hleft, ?_⟩
  · intro m _ hm
    omega
  · intro s ho h1 h2
    obtain ⟨b, j, hw, hd⟩ := hcovered ho h1 h2
    exact del_maximal hw hd
  · intro b j s hm hd h1 h2
    have hj : 1 ≤ j := by have := hm.1.1; omega
    have hjp := hm.1.2.1
    have hdel := (del_iff hj hjp.le).mp hd
    constructor
    · by_contra hh
      push Not at hh
      apply hleft hm.1
      apply (del_iff hj hjp.le).mpr
      refine ⟨hs, ?_⟩
      have hC : ((b * 2 ^ (p - j) : ℕ) : ℝ) ≤ σ := by exact_mod_cast hh
      push_cast at hC
      have hS : (σ : ℝ) < s := by exact_mod_cast h1
      have hwin := hdel.2
      rw [abs_lt] at hwin ⊢
      constructor <;> linarith [hwin.1, hwin.2]
    · by_contra hh
      push Not at hh
      have hDT : Del p b j τ := by
        apply (del_iff hj hjp.le).mpr
        refine ⟨ht, ?_⟩
        have hC : (τ : ℝ) ≤ ((b * 2 ^ (p - j) : ℕ) : ℝ) := by exact_mod_cast hh
        push_cast at hC
        have hS : (s : ℝ) < τ := by exact_mod_cast h2
        have hwin := hdel.2
        rw [abs_lt] at hwin ⊢
        constructor <;> linarith [hwin.1, hwin.2]
      exact (hright hm.1 hDT).2.2 s h1 h2 hd
  · intro b j hw hc hd
    obtain ⟨hcen, hscale, _⟩ := hright hw hd
    rcases hc with h | h <;> omega

