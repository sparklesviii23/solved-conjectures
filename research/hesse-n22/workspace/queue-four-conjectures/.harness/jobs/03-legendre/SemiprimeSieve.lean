import Mathlib

namespace LegendreResearch.Sieve

def PairAt (n : ℕ) (t : ℕ × ℕ) : Prop :=
  t.1.Prime ∧ t.2.Prime ∧ n/2 < t.1 ∧ t.1 ≤ n ∧ t.1 ≤ t.2

private theorem least_of_pair {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hle : p ≤ q) :
    (p*q).minFac = p := by
  have h : p*q ≠ 1 := by nlinarith [hp.two_le, hq.two_le, Nat.mul_le_mul hp.two_le hq.two_le]
  have hd := Nat.minFac_dvd (p*q)
  have hr := Nat.minFac_prime h
  apply le_antisymm (Nat.minFac_le_of_dvd hp.two_le (dvd_mul_right p q))
  rcases hr.dvd_mul.mp hd with hd | hd
  · exact ((Nat.prime_dvd_prime_iff_eq hr hp).mp hd).ge
  · exact hle.trans_eq ((Nat.prime_dvd_prime_iff_eq hr hq).mp hd).symm

theorem classification {n m : ℕ} (hn : 10 ≤ n) (hl : n^2 < m) (hu : m < (n+1)^2) :
    (n/2 < m.minFac ∧ ¬ m.Prime) ↔
      ∃! t : ℕ × ℕ, PairAt n t ∧ m = t.1*t.2 := by
  have hm : 1 < m := by nlinarith [Nat.pow_le_pow_left hn 2]
  constructor
  · rintro ⟨hs, hc⟩
    let p := m.minFac
    have hp : p.Prime := Nat.minFac_prime (by omega)
    obtain ⟨q, he⟩ := Nat.minFac_dvd m
    change m = p*q at he
    have hq2 : 2 ≤ q := by
      by_contra! h
      interval_cases q <;> simp_all
    have hpq : p ≤ q := Nat.minFac_le_of_dvd hq2 (he ▸ dvd_mul_left q p)
    have hpn : p ≤ n := by
      by_contra! h
      nlinarith [Nat.mul_le_mul (show n+1 ≤ p by omega) (show n+1 ≤ q by omega)]
    have hq : q.Prime := by
      by_contra h
      have hr := Nat.minFac_prime (n := q) (by omega)
      have hpr : p ≤ q.minFac := Nat.minFac_le_of_dvd hr.two_le
        ((Nat.minFac_dvd q).trans (he ▸ dvd_mul_left q p))
      have hsq := (Nat.pow_le_pow_left hpr 2).trans (Nat.minFac_sq_le_self (by omega) h)
      change n/2 < p at hs
      have ha : n+1 ≤ 2*p := by omega
      have hb : 4 ≤ p := by omega
      nlinarith only [hu, he, Nat.pow_le_pow_left ha 2, Nat.mul_le_mul_left p hsq,
        Nat.mul_le_mul_right (p^2) hb]
    refine ⟨(p,q), ⟨⟨hp,hq,hs,hpn,hpq⟩,he⟩, ?_⟩
    rintro ⟨a,b⟩ ⟨⟨ha,hb,_,_,hab⟩,he'⟩
    change m = a*b at he'
    have hpa : p = a := by dsimp [p]; rw [he', least_of_pair ha hb hab]
    apply Prod.ext hpa.symm
    change b = q
    exact Nat.eq_of_mul_eq_mul_left hp.pos (by simpa [← hpa] using he'.symm.trans he)
  · rintro ⟨⟨p,q⟩, ⟨⟨hp,hq,hs,_,hle⟩,he⟩, _⟩
    change m = p*q at he
    subst m
    exact ⟨(least_of_pair hp hq hle).symm ▸ hs,
      Nat.not_prime_of_dvd_of_lt (dvd_mul_right p q) hp.two_le (by nlinarith [Nat.mul_le_mul_left p hq.two_le, hp.pos])⟩

theorem small_indices {n : ℕ} (hn : 1 ≤ n) (hu : n < 10) :
    ∃ p ∈ Set.Ioo (n^2) ((n+1)^2), Nat.Prime p := by
  interval_cases n <;> first
    | exact ⟨2, by decide, by decide⟩
    | exact ⟨5, by decide, by decide⟩
    | exact ⟨11, by decide, by decide⟩
    | exact ⟨17, by decide, by decide⟩
    | exact ⟨29, by decide, by decide⟩
    | exact ⟨37, by decide, by decide⟩
    | exact ⟨53, by decide, by decide⟩
    | exact ⟨67, by decide, by decide⟩
    | exact ⟨83, by decide, by decide⟩

theorem two_in_one_row :
    PairAt 21 (11,41) ∧ PairAt 21 (11,43) ∧
      21^2 < 11*41 ∧ 11*43 < (21+1)^2 := by
  unfold PairAt
  decide

theorem crude_bound_obstruction :
    ((Finset.Ioo (13^2) (14^2)).filter (fun m : ℕ => 13/2 < m.minFac)) =
        {173,179,181,187,191,193} ∧
    ((Finset.Ioc (13/2) 13).filter Nat.Prime) = {7,11,13} := by
  constructor
  · ext a
    simp only [Finset.mem_filter, Finset.mem_Ioo, Finset.mem_insert, Finset.mem_singleton]
    by_cases lo : 170 ≤ a
    · by_cases hi : a ≤ 195
      · interval_cases a <;> norm_num
      · omega
    · omega
  · decide

#print axioms crude_bound_obstruction
#print axioms classification
#print axioms small_indices
#print axioms two_in_one_row

end LegendreResearch.Sieve
