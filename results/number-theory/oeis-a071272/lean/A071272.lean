import Std

/-!
# The carry criterion for shifted palindromes (OEIS A071272)

The main result is stated for column addition. If a reflected raw column list
has a carry-free units column, then its fixed-width normalized digits
are reflected exactly when all raw columns are below the base.
The paper supplies the integer-to-column interpretation.
-/

namespace A071272

/-- Reflection about the center of columns numbered 0 through M. -/
def Reflected (M : Nat) (a : Nat → Nat) : Prop :=
  ∀ i : Nat, i ≤ M → a i = a (M - i)

private theorem carry_bits_unique
    {b x y p q : Nat} (hb : 2 ≤ b)
    (hx : x ≤ 1) (hy : y ≤ 1) (hp : p ≤ 1) (hq : q ≤ 1)
    (he : x + b * q = y + b * p) : x = y ∧ p = q := by
  have hp' : p = 0 ∨ p = 1 := by omega
  have hq' : q = 0 ∨ q = 1 := by omega
  obtain hp0 | hp1 := hp'
  · obtain hq0 | hq1 := hq'
    · simp [hp0, hq0] at he
      constructor <;> omega
    · simp [hp0, hq1] at he
      omega
  · obtain hq0 | hq1 := hq'
    · simp [hp1, hq0] at he
      omega
    · simp [hp1, hq1] at he
      constructor <;> omega

/-- The normalized digits are reflected iff no raw column reaches the base. -/
theorem reflected_digits_iff_carry_free
    (b M : Nat) (a d c : Nat → Nat)
    (hb : 2 ≤ b) (ha : Reflected M a) (ha0 : a 0 < b)
    (hc0 : c 0 = 0) (hc1 : ∀ i, i ≤ M + 1 → c i ≤ 1)
    (hd : ∀ i, i ≤ M → d i < b)
    (hstep : ∀ i, i ≤ M → a i + c i = d i + b * c (i + 1)) :
    Reflected M d ↔ ∀ i, i ≤ M → a i < b := by
  have lower_zero : ∀ i, i ≤ M → c i = 0 → a i < b → c (i + 1) = 0 := by
    intro i hi hz hal
    have hbit : c (i + 1) = 0 ∨ c (i + 1) = 1 := by
      have := hc1 (i + 1) (by omega)
      omega
    obtain h | h := hbit
    · exact h
    · have hst := hstep i hi
      rw [hz, h, Nat.mul_one] at hst
      omega
  constructor
  · intro hds
    have mirrored : ∀ i, i ≤ M →
        c i = c (M - i) ∧ c (i + 1) = c (M - i + 1) := by
      intro i hi
      let j := M - i
      have hj : j ≤ M := by dsimp [j]; omega
      have s := hstep i hi
      have t := hstep j hj
      have har : a i = a j := ha i hi
      have hdr : d i = d j := hds i hi
      rw [har, hdr] at s
      have he : c i + b * c (j + 1) = c j + b * c (i + 1) := by omega
      exact carry_bits_unique hb
        (hc1 i (by omega)) (hc1 j (by omega))
        (hc1 (i + 1) (by omega)) (hc1 (j + 1) (by omega)) he
    have two_step : ∀ i, i + 1 ≤ M → c (i + 2) = c i := by
      intro i hi
      have h1 := (mirrored i (by omega)).1
      have h2 := (mirrored (i + 1) hi).2
      have hj : M - (i + 1) + 1 = M - i := by omega
      rw [hj] at h2
      exact h2.trans h1.symm
    have zeros : ∀ i, i ≤ M → c i = 0 ∧ c (i + 1) = 0 := by
      intro i
      induction i with
      | zero =>
        intro _
        exact ⟨hc0, lower_zero 0 (by omega) hc0 ha0⟩
      | succ i ih =>
        intro hi
        have hprev := ih (by omega)
        exact ⟨hprev.2, (two_step i (by omega)).trans hprev.1⟩
    intro i hi
    have hz := zeros i hi
    have hst := hstep i hi
    rw [hz.1, hz.2, Nat.mul_zero] at hst
    have := hd i hi
    omega
  · intro hal
    have zeros : ∀ i, i ≤ M + 1 → c i = 0 := by
      intro i
      induction i with
      | zero => exact fun _ => hc0
      | succ i ih =>
        intro hi
        exact lower_zero i (by omega) (ih (by omega)) (hal i (by omega))
    have normalized : ∀ i, i ≤ M → a i = d i := by
      intro i hi
      have hst := hstep i hi
      rw [zeros i (by omega), zeros (i + 1) (by omega), Nat.mul_zero] at hst
      simpa only [Nat.add_zero] using hst
    intro i hi
    exact (normalized i hi).symm.trans ((ha i hi).trans (normalized (M - i) (by omega)))

/-- The shifted raw list can be written as a padded palindrome and its reflection. -/
theorem sum_of_reflections (M : Nat) (a : Nat → Nat) :
    Reflected M (fun i => a i + a (M - i)) := by
  intro i hi
  have h : M - (M - i) = i := by omega
  change a i + a (M - i) = a (M - i) + a (M - (M - i))
  rw [h, Nat.add_comm]

/-- The first column of the shifted sum contains just the low digit.
The raw column bound and normalization imply the 0/1 carry invariant. -/
theorem bounded_carries
    (b M : Nat) (a d c : Nat → Nat)
    (hb : 2 ≤ b) (hc0 : c 0 = 0)
    (ha : ∀ i, i ≤ M → a i ≤ 2 * (b - 1))
    (hstep : ∀ i, i ≤ M → a i + c i = d i + b * c (i + 1)) :
    ∀ i, i ≤ M + 1 → c i ≤ 1 := by
  intro i
  induction i with
  | zero => intro _; omega
  | succ i ih =>
    intro hi
    have hia : i ≤ M := by omega
    have hc := ih (by omega)
    have hraw := ha i hia
    have hst := hstep i hia
    by_cases h : c (i + 1) ≤ 1
    · exact h
    · have hk : 2 ≤ c (i + 1) := by omega
      have hm : b * 2 ≤ b * c (i + 1) := Nat.mul_le_mul_left b hk
      rw [Nat.mul_comm b 2] at hm
      omega

/-- The original digits, with zeroes in columns above the leading digit. -/
def padded (L : Nat) (d : Nat → Nat) (i : Nat) : Nat :=
  if i < L then d i else 0

/-- The shifted digit in a raw column equals the reflected padded digit. -/
theorem shifted_eq_reflection
    (l s : Nat) (d : Nat → Nat) (hs : Reflected l d)
    (i : Nat) (hi : i ≤ l + s) :
    (if s ≤ i then padded (l + 1) d (i - s) else 0) =
    padded (l + 1) d (l + s - i) := by
  by_cases h : s ≤ i
  · rw [if_pos h]
    have hleft : i - s < l + 1 := by omega
    have hright : l + s - i < l + 1 := by omega
    have he : l - (i - s) = l + s - i := by omega
    unfold padded
    rw [if_pos hleft, if_pos hright, ← he]
    exact hs (i - s) (by omega)
  · have hright : ¬(l + s - i < l + 1) := by omega
    rw [if_neg h]
    unfold padded
    rw [if_neg hright]

/-- The exact raw columns of an unshifted plus shifted palindrome are symmetric. -/
theorem shifted_raw_reflected
    (l s : Nat) (d : Nat → Nat) (hd : Reflected l d) :
    Reflected (l + s) (fun i =>
      padded (l + 1) d i + (if s ≤ i then padded (l + 1) d (i - s) else 0)) := by
  intro i hi
  have hr := sum_of_reflections (l + s) (padded (l + 1) d) i hi
  dsimp only at hr ⊢
  rw [shifted_eq_reflection l s d hd i hi,
    shifted_eq_reflection l s d hd (l + s - i) (by omega)]
  exact hr

/-- If the shifted product overflows its nominal width, the input leading
digit must be the maximum digit. Here B = b^(L-1), S = b^s, and
b*S*B is the threshold for overflow. -/
theorem overflow_forces_max_digit
    (b B S m d : Nat)
    (hb : 2 ≤ b) (hB : 0 < B) (hS : b ≤ S)
    (hd : d < b) (hlead : m < (d + 1) * B)
    (hover : (S * b) * B ≤ (S + 1) * m) :
    d = b - 1 := by
  by_cases h : d = b - 1
  · exact h
  · have hd' : d + 1 ≤ b - 1 := by omega
    have hmul1 := Nat.mul_le_mul_right B hd'
    have hmul2 := Nat.mul_le_mul_left (S + 1) (show m ≤ (b - 1) * B by omega)
    have hb' : b - 1 + 1 = b := by omega
    have hlt : (S + 1) * (b - 1) < S * b := by
      calc
        (S + 1) * (b - 1) = S * (b - 1) + (b - 1) := by
          rw [Nat.add_mul, Nat.one_mul]
        _ < S * (b - 1) + S := by omega
        _ = S * b := by rw [← Nat.mul_succ, hb']
    have hmul3 : ((S + 1) * (b - 1)) * B < (S * b) * B :=
      Nat.mul_lt_mul_of_pos_right hlt hB
    rw [← Nat.mul_assoc] at hmul2
    omega

/-- Decimal one-place shift, at column level: reflection of the normalized
digits is equivalent to the true adjacent-pair test. Here l is the leading
index, so the original palindrome has l + 1 digits. -/
theorem decimal_adjacent_test
    (l : Nat) (a d c : Nat → Nat)
    (hs : Reflected l a) (ha : ∀ i, i ≤ l → a i < 10)
    (hc0 : c 0 = 0)
    (hd : ∀ i, i ≤ l + 1 → d i < 10)
    (hstep : ∀ i, i ≤ l + 1 →
      (padded (l + 1) a i + (if 1 ≤ i then padded (l + 1) a (i - 1) else 0)) +
        c i = d i + 10 * c (i + 1)) :
    Reflected (l + 1) d ↔ ∀ j, j < l → a j + a (j + 1) < 10 := by
  let r (i : Nat) := padded (l + 1) a i +
    (if 1 ≤ i then padded (l + 1) a (i - 1) else 0)
  have hp : ∀ i, padded (l + 1) a i < 10 := by
    intro i
    unfold padded
    split
    · exact ha i (by omega)
    · decide
  have hbnd : ∀ i, i ≤ l + 1 → r i ≤ 2 * (10 - 1) := by
    intro i _
    have hpi := hp i
    have hpj := hp (i - 1)
    dsimp only [r]
    split <;> omega
  have hr0 : r 0 < 10 := by
    change padded (l + 1) a 0 +
      (if 1 ≤ (0 : Nat) then padded (l + 1) a (0 - 1) else 0) < 10
    simpa only [if_neg (by decide : ¬ 1 ≤ (0 : Nat)), Nat.add_zero] using hp 0
  have href : Reflected (l + 1) r := shifted_raw_reflected l 1 a hs
  rw [reflected_digits_iff_carry_free 10 (l + 1) r d c (by decide) href hr0 hc0
    (bounded_carries 10 (l + 1) r d c (by decide) hc0 hbnd hstep) hd hstep]
  constructor
  · intro h j hj
    have hh := h (j + 1) (by omega)
    have h1 : 1 ≤ j + 1 := by omega
    have h2 : j + 1 < l + 1 := by omega
    have h3 : j < l + 1 := by omega
    dsimp only [r] at hh
    simp only [if_pos h1, Nat.add_sub_cancel, padded, if_pos h2, if_pos h3] at hh
    omega
  · intro h i hi
    by_cases h0 : i = 0
    · simpa only [h0] using hr0
    · have h1 : 1 ≤ i := by omega
      dsimp only [r]
      rw [if_pos h1]
      by_cases h2 : i < l + 1
      · have h3 : i - 1 < l + 1 := by omega
        have h4 : (i - 1) + 1 = i := by omega
        have hh := h (i - 1) (by omega)
        rw [h4] at hh
        simp only [padded, if_pos h2, if_pos h3]
        omega
      · rw [padded, if_neg h2, Nat.zero_add]
        exact hp (i - 1)

/-- The actual carry-in produced by Euclidean division of the raw sums. -/
def carry (b : Nat) (a : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i + 1 => (a i + carry b a i) / b

/-- The actual normalized digit in each column. -/
def digit (b : Nat) (a : Nat → Nat) (i : Nat) : Nat :=
  (a i + carry b a i) % b

/-- Decimal one-place shift with explicit normalization; no carry sequence
or column equations are assumed. This concerns the nominal columns. -/
theorem decimal_shifted_palindrome
    (l : Nat) (a : Nat → Nat)
    (hs : Reflected l a) (ha : ∀ i, i ≤ l → a i < 10) :
    Reflected (l + 1) (digit 10 (fun i => padded (l + 1) a i +
      (if 1 ≤ i then padded (l + 1) a (i - 1) else 0))) ↔
      ∀ j, j < l → a j + a (j + 1) < 10 := by
  let r (i : Nat) := padded (l + 1) a i +
    (if 1 ≤ i then padded (l + 1) a (i - 1) else 0)
  change Reflected (l + 1) (digit 10 r) ↔ _
  apply decimal_adjacent_test l a (digit 10 r) (carry 10 r) hs ha rfl
  · intro i _
    exact Nat.mod_lt _ (by decide)
  · intro i _
    change r i + carry 10 r i =
      (r i + carry 10 r i) % 10 + 10 * ((r i + carry 10 r i) / 10)
    exact (Nat.mod_add_div _ _).symm

/-- The concrete false shortcut from the OEIS comment. -/
theorem middle_only_counterexample :
    (19091 : Nat) * 11 = 210001 ∧ 0 + 9 < 10 ∧ 9 + 1 ≥ 10 := by
  decide

#print axioms reflected_digits_iff_carry_free
#print axioms sum_of_reflections
#print axioms bounded_carries
#print axioms shifted_raw_reflected
#print axioms overflow_forces_max_digit
#print axioms decimal_adjacent_test
#print axioms decimal_shifted_palindrome
#print axioms middle_only_counterexample

end A071272
