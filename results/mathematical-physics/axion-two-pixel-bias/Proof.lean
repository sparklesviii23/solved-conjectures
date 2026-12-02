import Std

/-! Finite arithmetic for the angular Fourier reproducer.
This file does not formalize the analytic or statistical argument. -/
namespace TwoPixel

/-- The Fejér coefficient at absolute frequency k, scaled by its denominator. -/
def fejerNumerator (s k : Nat) : Nat := s - k

/-- Twice the wide Fejér kernel minus the narrow one, scaled by q.
In the wide term the factor 2 cancels the denominator 2q. -/
def cutoffNumerator (q k : Nat) : Nat :=
  fejerNumerator (2*q) k - fejerNumerator q k

theorem cutoff_flat (q k : Nat) (hk : k ≤ q) :
    cutoffNumerator q k = q := by
  unfold cutoffNumerator fejerNumerator
  omega

theorem cutoff_middle (q k : Nat) (hk : q ≤ k) :
    cutoffNumerator q k = 2*q-k := by
  unfold cutoffNumerator fejerNumerator
  omega

theorem cutoff_zero (q k : Nat) (hk : 2*q ≤ k) :
    cutoffNumerator q k = 0 := by
  unfold cutoffNumerator fejerNumerator
  omega

/-- Frequencies eligible for reproduction cannot alias at the angular grid. -/
theorem no_alias (q k l : Int)
    (hq : 0 ≤ q) (hklo : -q ≤ k) (hkhi : k ≤ q)
    (hllo : -(2*q) ≤ l) (hlhi : l ≤ 2*q)
    (h : (k-l) % (4*q+1) = 0) : k = l := by
  have hn : 0 < 4*q+1 := by omega
  by_cases hkl : l ≤ k
  · have hp : 0 ≤ k-l := by omega
    have hb : k-l < 4*q+1 := by omega
    rw [Int.emod_eq_of_lt hp hb] at h
    omega
  · have hp : 0 ≤ k-l+(4*q+1) := by omega
    have hb : k-l+(4*q+1) < 4*q+1 := by omega
    have hadd : (k-l+(4*q+1)) % (4*q+1) = 0 := by
      rw [Int.add_emod, h, Int.emod_self, Int.zero_add, Int.zero_emod]
    rw [Int.emod_eq_of_lt hp hb] at hadd
    omega

#print axioms cutoff_flat
#print axioms cutoff_middle
#print axioms cutoff_zero
#print axioms no_alias
end TwoPixel
