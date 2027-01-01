import Std

/- Rotation numbers are measured in cycles. The rational verifier encloses
   10^9 times each in the open unit neighbourhood of the corresponding
   integer below. The error for a resonance of order ≤ 4 is less than 4. -/
namespace Satellite

def orderFour (k l : Int) : Prop :=
  1 ≤ k.natAbs + l.natAbs ∧ k.natAbs + l.natAbs ≤ 4

def offset (k l m : Int) : Int :=
  1993513 * k + 407848903 * l - 1000000000 * m

set_option maxHeartbeats 1500000

theorem resonanceMargin (k l m : Int) (ord : orderFour k l) :
    1990004 < (offset k l m).natAbs := by
  unfold orderFour at ord
  unfold offset
  have casesL : l = -4 ∨ l = -3 ∨ l = -2 ∨ l = -1 ∨ l = 0 ∨
      l = 1 ∨ l = 2 ∨ l = 3 ∨ l = 4 := by omega
  have casesM : m ≤ -2 ∨ m = -1 ∨ m = 0 ∨ m = 1 ∨ 2 ≤ m := by omega
  rcases casesM with h | rfl | rfl | rfl | h <;>
    rcases casesL with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> omega

/- The assertion applies after clearing any positive common denominator.
   u and v stand for the two rotation numbers scaled by 10^9 times D. -/
theorem noResonance (D u v k l m : Int) (positive : 0 < D)
    (hu : (u - 1993513 * D).natAbs < D.natAbs)
    (hv : (v - 407848903 * D).natAbs < D.natAbs)
    (ord : orderFour k l) :
    1990000 * D.natAbs < (k * u + l * v - 1000000000 * m * D).natAbs := by
  have base := resonanceMargin k l m ord
  have big := Nat.mul_lt_mul_of_pos_right base (Int.natAbs_pos.mpr (by omega : D ≠ 0))
  have small := Nat.add_le_add (Nat.mul_le_mul_left k.natAbs (Nat.le_of_lt hu))
    (Nat.mul_le_mul_left l.natAbs (Nat.le_of_lt hv))
  rw [← Nat.add_mul] at small
  have tiny := Nat.le_trans small (Nat.mul_le_mul_right D.natAbs ord.2)
  have ident : k * u + l * v - 1000000000 * m * D =
      offset k l m * D + k * (u - 1993513 * D) + l * (v - 407848903 * D) := by
    unfold offset
    simp only [Int.mul_sub, Int.sub_mul, Int.add_mul]
    simp only [Int.mul_left_comm, Int.mul_comm]
    omega
  rw [ident]
  rw [← Int.natAbs_mul] at big
  rw [← Int.natAbs_mul, ← Int.natAbs_mul] at tiny
  omega

end Satellite

#print axioms Satellite.resonanceMargin
#print axioms Satellite.noResonance
