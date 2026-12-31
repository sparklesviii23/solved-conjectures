import Std
namespace Takeaway

/- A common multiple at most n for two different tail entries must
   equal three times the smaller and twice the larger. -/
theorem tail_edge (n x y z : Nat)
    (hx : n < 4 * x) (hxy : x < y) (_hy : 2 * y ≤ n)
    (hz : 0 < z) (hu : z ≤ n) (dx : x ∣ z) (dy : y ∣ z) :
    z = 3 * x ∧ z = 2 * y := by
  have multiples (a : Nat) (ha : n < 4 * a) (d : a ∣ z) :
      z = a ∨ z = 2 * a ∨ z = 3 * a := by
    obtain ⟨k, hk⟩ := d
    have lt : k < 4 := by
      apply Nat.lt_of_not_ge
      intro h
      have := Nat.mul_le_mul_left a h
      omega
    have alt : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 := by omega
    rcases alt with rfl | rfl | rfl | rfl <;> omega
  have ex := multiples x hx dx
  have ey := multiples y (by omega) dy
  omega

/- If the option values are stored with their common parity shift removed,
   testing them in shifted order recovers the mex of the true options. -/
def Mex (U : Nat → Prop) (g : Nat) := (¬U g) ∧ (∀ j, j < g → U j)

theorem shift (U : Nat → Prop) (p g : Nat) :
    Mex (fun j => U (j ^^^ p)) g ↔
      (¬ U (g ^^^ p)) ∧ (∀ i, i ^^^ p < g → U i) := by
  constructor
  · intro h
    refine ⟨h.1, fun i hi => ?_⟩
    have hh : U ((i ^^^ p) ^^^ p) := h.2 _ hi
    rw [Nat.xor_assoc, Nat.xor_self, Nat.xor_zero] at hh
    exact hh
  · intro h
    refine ⟨h.1, fun i hi => h.2 _ ?_⟩
    rw [Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]
    exact hi

#print axioms tail_edge
#print axioms shift
end Takeaway
