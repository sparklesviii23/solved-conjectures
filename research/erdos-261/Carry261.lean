import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-! Raw long-block obstruction for exact words. Lists start at the low bit. -/
namespace Carry261
abbrev Word := List Bool

def val : Word → ℤ
  | [] => 0
  | b::w => (if b then 1 else 0) + 2 * val w

def D : Word → ℤ
  | [] => 0
  | _::w => 2 * (D w + val w)

def flip (w : Word) : Word := w.map Bool.not

lemma val_append (u v : Word) :
    val (u ++ v) = val u + 2^u.length * val v := by
  induction u with
  | nil => simp [val]
  | cons b u ih =>
    simp only [List.cons_append, val, List.length_cons, pow_succ, ih]
    ring

lemma D_append (u v : Word) :
    D (u ++ v) = D u + 2^u.length * (D v + (u.length : ℤ)*val v) := by
  induction u with
  | nil => simp [D]
  | cons b u ih =>
    simp only [List.cons_append, D, val_append u v, List.length_cons, pow_succ,
      Nat.cast_add, Nat.cast_one, ih]
    ring

lemma val_flip (w : Word) :
    val w + val (flip w) = 2^w.length - 1 := by
  induction w with
  | nil => simp [val, flip]
  | cons b w ih =>
    rw [show flip (b::w) = (!b)::flip w from rfl, List.length_cons, pow_succ]
    cases b <;> simp only [val, Bool.not_true, Bool.not_false, Bool.false_eq_true,
      ↓reduceIte] <;> linarith

lemma D_flip (w : Word) :
    D w + D (flip w) = ((w.length:ℤ)-2)*2^w.length + 2 := by
  induction w with
  | nil => norm_num [D, flip]
  | cons b w ih =>
    rw [show flip (b::w) = (!b)::flip w from rfl, List.length_cons, pow_succ,
      Nat.cast_add, Nat.cast_one]
    rw [D, D]
    linarith [val_flip w]

def err (H : ℤ) (q : Word) : ℤ :=
  H * val q - D q - (H - (q.length : ℤ))*2^q.length

lemma complement (H : ℤ) (w : Word) :
    err H (true::w) =
      2^(w.length+2) - H * val (true::flip w) + D (true::flip w) - 2 := by
  have h := val_flip w
  have hv : val (flip w) = 2^w.length - 1 - val w := by omega
  have hd : D (flip w) = ((w.length:ℤ)-2)*2^w.length + 2 - D w := by
    linarith [D_flip w]
  simp only [err, List.length_cons, D, val, ↓reduceIte, Nat.cast_add, Nat.cast_one,
    hv, hd, pow_succ]
  ring

def A (H : ℤ) (k : ℕ) (z w : Word) : ℤ :=
  2^(k+1) * (2^(w.length+1) - (H - (z.length:ℤ)) * val w + D w) - val z

def T (H : ℤ) (m : ℕ) (z : Word) : ℤ :=
  D z - (H - 2^m)*val z - 2

lemma split_identity (H : ℤ) (m k : ℕ) (z w : Word)
    (hlen : z.length = m+(k+1)) :
    2^((z++w).length+1) - H*val (z++w) + D (z++w) - 2 =
      2^m * A H k z w + T H m z := by
  rw [val_append, D_append, List.length_append, Nat.add_assoc, pow_add]
  unfold A T
  rw [show (2:ℤ)^z.length = 2^m * 2^(k+1) by rw [hlen, pow_add]]
  ring

theorem error_split (H : ℤ) (m k : ℕ) (u v : Word)
    (hlen : u.length+1 = m+(k+1)) :
    err H (true::(u++v)) =
      2^m * A H k (true::flip u) (flip v) + T H m (true::flip u) := by
  rw [complement, ←split_identity H m k (true::flip u) (flip v)
    (by simpa [flip] using hlen)]
  simp only [flip, List.map_append, List.cons_append, List.length_append, List.length_cons,
    List.length_map]

lemma A_odd (H : ℤ) (k : ℕ) (u w : Word) :
    ∃ a : ℤ, A H k (true::u) w = 2*a + 1 := by
  refine ⟨2^k * (2^(w.length+1) - (H - ((true::u).length:ℤ))*val w + D w) - val u - 1, ?_⟩
  simp only [A, val, ↓reduceIte, pow_succ]
  ring

theorem forced_carry (H : ℤ) (m k : ℕ) (u v : Word)
    (hlen : u.length+1 = m+(k+1)) (h : err H (true::(u++v)) = 0) :
    ∃ a : ℤ, T H m (true::flip u) = 2^m * (2*a+1) ∧
             A H k (true::flip u) (flip v) = -(2*a+1) := by
  rw [error_split H m k u v hlen] at h
  obtain ⟨x, hx⟩ := A_odd H k (flip u) (flip v)
  rw [hx] at h ⊢
  refine ⟨-x-1, ?_, ?_⟩
  · linarith
  · ring

theorem cannot_vanish (H : ℤ) (m k : ℕ) (u v : Word)
    (hlen : u.length+1 = m+(k+1)) (h : err H (true::(u++v)) = 0) :
    T H m (true::flip u) ≠ 0 ∧ A H k (true::flip u) (flip v) ≠ 0 := by
  obtain ⟨a,ht,ha⟩ := forced_carry H m k u v hlen h
  rw [ht, ha]
  exact ⟨mul_ne_zero (pow_ne_zero _ (by norm_num)) (by omega), by omega⟩

#print axioms Carry261.forced_carry
#print axioms Carry261.cannot_vanish
end Carry261
