import Lean.Elab.Tactic.Omega

/-!
The endpoint argument in the Degni–Drisko all-length candidate.

The geometric hypothesis `hreflect`, which furnishes a window covering
the reflection of each interior odd point, is *not* proved in this file.
No claim of formalizing the complete conjecture is made.
-/

namespace DegniDriskoAudit

def OddIndex (x : Int) : Prop := ∃ k : Int, x = 2 * k + 1

theorem reflected_odd (m x : Int) (hx : OddIndex x) :
    OddIndex (2 * m - x) := by
  obtain ⟨k, hk⟩ := hx
  exact ⟨m - k - 1, by omega⟩

/--
The local conclusion of the reflection argument needs only that the
reflected image of the interior avoids both endpoints. It does not need
an equality of intervals or an assumption about a connected union.
-/
theorem endpoint_reflection
    (left right mid : Int)
    (hl : left < mid) (hr : mid < right)
    (hlo : OddIndex left) (hro : OddIndex right)
    (hsafe : ∀ x : Int, left < x → x < right → OddIndex x →
      2 * mid - x ≠ left ∧ 2 * mid - x ≠ right) :
    left + right = 2 * mid := by
  by_cases heq : left + right = 2 * mid
  · exact heq
  by_cases h : left + right < 2 * mid
  · let x := 2 * mid - right
    have hx : left < x := by dsimp [x]; omega
    have hx' : x < right := by dsimp [x]; omega
    have ho : OddIndex x := reflected_odd mid right hro
    have bad : 2 * mid - x = right := by dsimp [x]; omega
    exact False.elim ((hsafe x hx hx' ho).2 bad)
  · let x := 2 * mid - left
    have hx : left < x := by dsimp [x]; omega
    have hx' : x < right := by dsimp [x]; omega
    have ho : OddIndex x := reflected_odd mid left hlo
    have bad : 2 * mid - x = left := by dsimp [x]; omega
    exact False.elim ((hsafe x hx hx' ho).1 bad)

/--
The right endpoint may belong to one exceptional window. A covering
window produced by reflection cannot be that window if its center is
interior or if its scale squared is strictly smaller than N.
-/
theorem endpoint_reflection_with_exception
    {Window : Type}
    (left right mid : Int) (N : Nat)
    (cover : Window → Int → Prop) (center : Window → Int)
    (scale : Window → Nat) (exc : Window)
    (hl : left < mid) (hr : mid < right)
    (hlo : OddIndex left) (hro : OddIndex right)
    (hleft : ∀ w, ¬ cover w left)
    (hright : ∀ w, cover w right → w = exc)
    (hcenter : right ≤ center exc)
    (hscale : N ≤ scale exc * scale exc)
    (hreflect : ∀ x : Int, left < x → x < right → OddIndex x →
       ∃ w, cover w (2 * mid - x) ∧
         (center w < right ∨ scale w * scale w < N)) :
    left + right = 2 * mid := by
  apply endpoint_reflection left right mid hl hr hlo hro
  intro x hxl hxr hxo
  obtain ⟨w, hw, hwhy⟩ := hreflect x hxl hxr hxo
  constructor
  · intro heq
    rw [heq] at hw
    exact hleft w hw
  · intro heq
    rw [heq] at hw
    have hexc := hright w hw
    subst w
    rcases hwhy with hi | hf
    · omega
    · omega

/-- Finer reflected windows are too small to be the occupied exception. -/
theorem finer_scale_excluded (B Q q N : Nat)
    (hN : N = B * Q) (hB : q < B) (hQ : q < Q) :
    q * q < N := by
  rw [hN]
  exact Nat.mul_lt_mul_of_lt_of_le hB (by omega) (by omega)

/-- Divisibility gives at least half the exponent to an occupied window. -/
theorem occupied_scale_large (n d : Nat)
    (h : d ∣ n) (hp : 0 < d) (hlt : d < n) :
    2 ^ n ≤ (2 ^ (n - d)) * (2 ^ (n - d)) := by
  obtain ⟨k, hk⟩ := h
  have h₂ : 2 ≤ k := by
    by_cases hyes : 2 ≤ k
    · exact hyes
    · have hh : k = 0 ∨ k = 1 := by omega
      rcases hh with h0 | h1
      · simp [h0] at hk
        omega
      · simp [h1] at hk
        omega
  have hdd : d * 2 ≤ d * k := Nat.mul_le_mul_left d h₂
  have hnd : d + d ≤ n := by
    rw [hk]
    simpa [Nat.mul_succ] using hdd
  rw [← Nat.pow_add]
  exact Nat.pow_le_pow_right (by omega) (by omega)

/-- Clearing the positive window denominator gives an exact deletion test. -/
def deletionTest (point center : Int) (denominator : Nat) : Prop :=
  (point - center).natAbs * (denominator - 1) < center.toNat

/--
Arithmetic check for the two windows in the near miss at length 21.
Maximality and full gap coverage are checked separately in the replay.
-/
theorem weaker_endpoint_diagnostic :
    deletionTest 339303 339968 512 ∧
    deletionTest 339303 339304 262144 ∧
    (339285 : Int) + 339303 ≠ 2 * 339296 := by
  unfold deletionTest
  decide

#print axioms DegniDriskoAudit.endpoint_reflection
#print axioms DegniDriskoAudit.endpoint_reflection_with_exception
#print axioms DegniDriskoAudit.occupied_scale_large
#print axioms DegniDriskoAudit.weaker_endpoint_diagnostic

end DegniDriskoAudit
