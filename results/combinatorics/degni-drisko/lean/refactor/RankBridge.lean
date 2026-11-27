import GrayNecklaces.Assembly

namespace GrayNecklaces
open Tiozzo

/-- The actual center's right endpoint gives the even canonical rank used
to recover the odd generator. The periodicity argument for recovering
the generator and identifying its tuning interval is separate. -/
theorem actual_even_generator_rank {A d : ℕ} (ha : IsActual A d) :
    ∃ r : Rank d, r.val = 2 ^ d - 1 - A ∧ Even r.val ∧ IsRepresentativeRank r := by
  have hd : 1 ≤ d := by have := ha.1; omega
  have hA3 := ha.2.2.1
  have hAo := ha.2.1
  have hAp := hAo.pos
  have hpow := two_pow_eq_two_mul hd
  obtain ⟨v, hv, hvp⟩ := hpow
  obtain ⟨a, hA⟩ := hAo
  let r : Rank d := ⟨2 ^ d - 1 - A, by omega⟩
  have hr : r.val = 2 ^ d - 1 - A := rfl
  have he : Even r.val := ⟨v - a - 1, by omega⟩
  have h2 : 2 ≤ r.val := by omega
  have hlead : IsLeader (2 ^ d - 1) A := (ha.good (p := d + 1) (by omega)).2.1
  refine ⟨r, hr, he, (isRep_iff hd r).2 (.inr (.inl ⟨he, h2, ?_⟩))⟩
  rwa [show 2 ^ d - 1 - r.val = A by omega]

/-- The signed-orbit rank formula gives the bound needed at the odd-length
terminal gap. -/
theorem representative_odd_index_bound {n : ℕ} (hn : 1 ≤ n)
    (r : Rank n) (hr : IsRepresentativeRank r) (ho : Odd r.val) :
    3 * (2 ^ n - r.val) ≤ 2 ^ n + 1 := by
  have hpow := two_pow_eq_two_mul hn
  obtain ⟨u, hu, _⟩ := hpow
  have hMo : Odd (2 ^ n + 1) := ⟨u, by omega⟩
  rcases (isRep_iff hn r).1 hr with h | ⟨he, _, _⟩ | ⟨_, hl⟩
  · have := ho.pos
    omega
  · exact ((Nat.not_even_iff_odd.mpr ho) he).elim
  · exact (hl.bounds hMo).2

end GrayNecklaces

#print axioms GrayNecklaces.actual_even_generator_rank
#print axioms GrayNecklaces.representative_odd_index_bound
