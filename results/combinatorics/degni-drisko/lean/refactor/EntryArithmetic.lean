import Mathlib

/-! Multiplicative inequality cores of the two occupied-entry scale regimes.
These lemmas do not assert the symbolic-necklace to dyadic-window bridge. -/

namespace GrayNecklaceEntry

theorem coarse_incompatible {B D w N R dist : ℝ}
    (hB : 0 < B) (hw : B ≤ w) (hD : 2 * B ≤ D) (hD2 : 2 < D)
    (hN : N = D * w) (hR : 0 < R)
    (hlower : R * (1 - 1 / w) ≤ dist)
    (hupper : dist * (1 - 2 / D) < R * (1 - 2 / B + 1 / N)) : False := by
  have hw0 : 0 < w := lt_of_lt_of_le hB hw
  have hD0 : 0 < D := by linarith
  have hN0 : 0 < N := by rw [hN]; positivity
  have h1 : 1 / w ≤ 1 / B := one_div_le_one_div_of_le hB hw
  have h2 : 2 / D ≤ 1 / B := by
    apply (div_le_div_iff₀ hD0 hB).2
    simpa using hD
  have hpos : 0 ≤ 1 - 2 / D := by
    have : 2 / D < 1 := (div_lt_one hD0).2 hD2
    linarith
  have hprod : (1 - 1 / w) * (1 - 2 / D) = 1 - 1 / w - 2 / D + 2 / N := by
    rw [hN]
    field_simp
    <;> ring
  have hsize : 1 - 2 / B + 1 / N ≤ (1 - 1 / w) * (1 - 2 / D) := by
    rw [hprod]
    have hn : 0 < 1 / N := by positivity
    have hB2 : 2 / B = (1 / B) + (1 / B) := by ring
    have hN2 : 2 / N = (1 / N) + (1 / N) := by ring
    linarith
  have hchain1 := mul_le_mul_of_nonneg_left hsize hR.le
  have hchain2 := mul_le_mul_of_nonneg_right hlower hpos
  rw [← mul_assoc] at hchain1
  exact (not_lt_of_ge (hchain1.trans hchain2)) hupper

theorem fine_distance_bound {A B q w K N T δ : ℝ}
    (hA : 0 < A) (hB : 0 < B) (hw : 0 < w) (hBw : 2 * w ≤ B)
    (hK : A ≤ K) (hN : N = B * q) (hT : T = A * q - K) (hden : 0 < N - 2 * w)
    (hδ : δ < T * w / (N - 2 * w)) : δ < A * w / B := by
  have hAK : A * (2 * w) ≤ B * K := by
    calc
      A * (2 * w) ≤ A * B := mul_le_mul_of_nonneg_left hBw hA.le
      _ = B * A := mul_comm _ _
      _ ≤ B * K := mul_le_mul_of_nonneg_left hK hB.le
  have hle : T * B ≤ A * (N - 2 * w) := by
    rw [hT, hN]
    nlinarith
  apply hδ.trans_le
  apply (div_le_div_iff₀ hden hB).2
  have := mul_le_mul_of_nonneg_right hle hw.le
  nlinarith

theorem fine_reflected_window_contains {A B w C δ : ℝ}
    (hB : 0 < B) (hw : 0 < w) (hBw : w < B)
    (hδ : δ < A * w / B) (hC : A - δ ≤ C) :
    δ < C * w / (B - w) := by
  have hd := (lt_div_iff₀ hB).1 hδ
  have hm := mul_le_mul_of_nonneg_right hC hw.le
  apply (lt_div_iff₀ (sub_pos.mpr hBw)).2
  nlinarith

end GrayNecklaceEntry

#print axioms GrayNecklaceEntry.coarse_incompatible
#print axioms GrayNecklaceEntry.fine_distance_bound
#print axioms GrayNecklaceEntry.fine_reflected_window_contains
