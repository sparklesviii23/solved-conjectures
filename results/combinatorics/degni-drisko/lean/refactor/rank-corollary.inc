/-- The even word immediately after the left gap index and the odd word at
    the right gap index differ in exactly one bit. The indices here use the
    reversed Gray ordering (index = 2^p - rank). -/
theorem gap_hamming_one (h87 : Theorem87) (hdisj : MaxWindowDisjoint)
    {p σ τ : ℕ} (hc : OddWindowGap p σ τ) (r t : Rank p)
    (hr : r.val = 2 ^ p - (σ + 1)) (ht : t.val = 2 ^ p - τ) :
    DifferInOneBit (grayWord r) (grayWord t) := by
  obtain ⟨e, c, hco, hsum, hlo, hσlt⟩ := reflection_gap h87 hdisj hc
  have hτ := hc.τ_lt
  have hστ := hc.hlt
  have hτpos := hc.τ_odd.pos
  have he : e + 1 ≤ p := by
    by_contra hh
    have : 2 ^ p ≤ 2 ^ e := Nat.pow_le_pow_right (by norm_num) (by omega)
    have : 2 ^ e ≤ c * 2 ^ e := Nat.le_mul_of_pos_left _ hco.pos
    omega
  apply differInOneBit_of_xor r t (e := e + 1) (by omega) he
  have hr' : r.val = 2 ^ p - 1 - σ := by omega
  have ht' : t.val = 2 ^ p - 1 - (τ - 1) := by omega
  rw [hr', ht', compl_xor p rfl (by omega) (by omega)]
  exact reflect_xor hco hsum hlo hσlt

