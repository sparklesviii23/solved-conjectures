import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two-register algebra for a single-lamination polygon corridor.
The polygon-to-corridor reduction and the Newton-inequality step are in PROOF.md. -/
noncomputable section
namespace SingleLamination
open Polynomial

def det (c p : ℂ) : ℝ := c.re * p.im - c.im * p.re
def dot (c p : ℂ) : ℝ := c.re * p.re + c.im * p.im

def Good (c p : ℂ) : Prop := 0 < det c p ∨ (det c p = 0 ∧ 0 < dot c p)

theorem det_nonneg {c p : ℂ} (h : Good c p) : 0 ≤ det c p := by
  rcases h with h | ⟨h, _⟩ <;> linarith

theorem good_ne {c p : ℂ} (h : Good c p) : c ≠ 0 ∧ p ≠ 0 := by
  constructor
  · intro hc
    subst c
    simp [Good, det, dot] at h
  · intro hp
    subst p
    simp [Good, det, dot] at h

theorem good_const {c p : ℝ} (hc : 0 < c) (hp : 0 < p) :
    Good (c : ℂ) (p : ℂ) := by
  exact Or.inr ⟨by simp [det], by simpa [dot] using mul_pos hc hp⟩

theorem add_left {c p : ℂ} (h : Good c p) : Good (c + p) p := by
  have hd : det (c+p) p = det c p := by simp [det]; ring
  have hp : dot (c+p) p = dot c p + p.re^2 + p.im^2 := by simp [dot]; ring
  rw [Good, hd, hp]
  rcases h with h | ⟨h, h'⟩
  · exact Or.inl h
  · exact Or.inr ⟨h, by linarith [sq_nonneg p.re, sq_nonneg p.im]⟩

theorem add_weighted {z c p : ℂ} (hz : 0 < z.im) (h : Good c p) :
    Good c (p + z*c) := by
  have hn : 0 < c.re^2 + c.im^2 := by
    by_contra! hle
    have hr : c.re = 0 := by nlinarith [sq_nonneg c.re, sq_nonneg c.im]
    have hi : c.im = 0 := by nlinarith [sq_nonneg c.re, sq_nonneg c.im]
    exact (good_ne h).1 (Complex.ext (by simpa using hr) (by simpa using hi))
  have hd : det c (p+z*c) = det c p + z.im * (c.re^2 + c.im^2) := by
    simp [det, Complex.mul_re, Complex.mul_im]; ring
  exact Or.inl (hd ▸ add_pos_of_nonneg_of_pos (det_nonneg h) (mul_pos hz hn))

def ev (z : ℂ) (f : ℝ[X]) : ℂ := f.eval₂ Complex.ofRealHom z

def corridor (c p : ℝ[X]) : List Bool → ℝ[X] × ℝ[X]
  | [] => (c,p)
  | false :: xs => corridor (c+p) p xs
  | true :: xs => corridor c (p+X*c) xs

theorem corridor_good (z : ℂ) (hz : 0 < z.im) (xs : List Bool) (c p : ℝ[X])
    (h : Good (ev z c) (ev z p)) :
    Good (ev z (corridor c p xs).1) (ev z (corridor c p xs).2) := by
  induction xs generalizing c p with
  | nil => exact h
  | cons b xs ih =>
    cases b
    · exact ih (c+p) p (by simpa [ev, eval₂_add] using add_left h)
    · exact ih c (p+X*c)
        (by simpa [ev, eval₂_add, eval₂_mul] using add_weighted hz h)

theorem corridor_positive (x : ℝ) (hx : 0 ≤ x) (xs : List Bool) (c p : ℝ[X])
    (hc : 0 < c.eval x) (hp : 0 < p.eval x) :
    0 < (corridor c p xs).1.eval x ∧ 0 < (corridor c p xs).2.eval x := by
  induction xs generalizing c p with
  | nil => exact ⟨hc, hp⟩
  | cons b xs ih =>
    cases b
    · exact ih (c+p) p (by simpa using add_pos hc hp) hp
    · exact ih c (p+X*c) hc
        (by simpa using add_pos_of_pos_of_nonneg hp (mul_nonneg hx hc.le))

theorem ordinary_exit {c p : ℂ} (h : Good c p) (a b : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : 0 < a+b) :
    (a : ℂ)*p + (b : ℂ)*c ≠ 0 := by
  intro hz
  have hd : det c ((a : ℂ)*p + (b : ℂ)*c) = a * det c p := by
    simp [det, Complex.mul_re, Complex.mul_im]; ring
  have hp : dot c ((a : ℂ)*p + (b : ℂ)*c) =
      a * dot c p + b * (c.re^2+c.im^2) := by
    simp [dot, Complex.mul_re, Complex.mul_im]; ring
  rw [hz] at hd hp
  simp only [det, Complex.zero_re, Complex.zero_im, mul_zero, sub_zero] at hd
  simp only [dot, Complex.zero_re, Complex.zero_im, mul_zero, add_zero] at hp
  have hn : 0 < c.re^2+c.im^2 := by
    by_contra! hle
    have hr : c.re = 0 := by nlinarith [sq_nonneg c.re, sq_nonneg c.im]
    have hi : c.im = 0 := by nlinarith [sq_nonneg c.re, sq_nonneg c.im]
    exact (good_ne h).1 (Complex.ext (by simpa using hr) (by simpa using hi))
  rcases eq_or_lt_of_le ha with he | hpa
  · have hb' : 0 < b := by linarith
    rw [← he, zero_mul, zero_add] at hp
    exact (mul_pos hb' hn).ne' hp.symm
  · rcases h with h | ⟨_, h⟩
    · exact (mul_pos hpa h).ne' hd.symm
    · exact (add_pos_of_pos_of_nonneg (mul_pos hpa h) (mul_nonneg hb hn.le)).ne' hp.symm

theorem weighted_exit {z c p : ℂ} (hz : 0 < z.im) (h : Good c p) (a b : ℝ)
    (ha : 0 < a) (hb : 0 ≤ b) :
    (a : ℂ)*p + (b : ℂ)*z*c ≠ 0 := by
  have hscale : Good c ((a : ℂ)*p) := by
    have hd : det c ((a : ℂ)*p) = a*det c p := by
      simp [det, Complex.mul_re, Complex.mul_im]; ring
    have hp : dot c ((a : ℂ)*p) = a*dot c p := by
      simp [dot, Complex.mul_re, Complex.mul_im]; ring
    rcases h with h | ⟨h,h'⟩
    · exact Or.inl (hd ▸ mul_pos ha h)
    · exact Or.inr ⟨by rw [hd,h,mul_zero], hp ▸ mul_pos ha h'⟩
  rcases eq_or_lt_of_le hb with he | hb'
  · have hne := (good_ne hscale).2
    simpa [← he] using hne
  · have hz' : 0 < ((b : ℂ)*z).im := by
      simpa [Complex.mul_im] using mul_pos hb' hz
    exact (good_ne (add_weighted hz' hscale)).2

/-- The two possible exit forms, including either register as an ordinary exit. -/
def output (c p a b : ℝ) (xs : List Bool) (weighted : Bool) : ℝ[X] :=
  let r := corridor (C c) (C p) xs
  C a * r.2 + C b * (if weighted then X * r.1 else r.1)

theorem ev_conj (z : ℂ) (f : ℝ[X]) :
    ev (star z) f = star (ev z f) := by
  induction f using Polynomial.induction_on' with
  | add f g hf hg =>
    unfold ev at *
    rw [eval₂_add, eval₂_add, hf, hg, star_add]
  | monomial n a => simp [ev, eval₂_monomial, star_mul, star_pow, Complex.conj_ofReal, mul_comm]

theorem output_upper_ne {c p a b : ℝ} (hc : 0 < c) (hp : 0 < p)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : 0 < a+b) (xs : List Bool)
    (w : Bool) (hw : w = true → 0 < a) {z : ℂ} (hz : 0 < z.im) :
    ev z (output c p a b xs w) ≠ 0 := by
  have h := corridor_good z hz xs (C c) (C p) (by simpa [ev] using good_const hc hp)
  cases w
  · simpa [output, ev, eval₂_add, eval₂_mul] using ordinary_exit h a b ha hb hab
  · simpa [output, ev, eval₂_add, eval₂_mul, mul_assoc] using
      weighted_exit hz h a b (hw rfl) hb

theorem output_positive {c p a b x : ℝ} (hc : 0 < c) (hp : 0 < p)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : 0 < a+b) (xs : List Bool)
    (w : Bool) (hw : w = true → 0 < a) (hx : 0 ≤ x) :
    0 < (output c p a b xs w).eval x := by
  have h := corridor_positive x hx xs (C c) (C p) (by simpa) (by simpa)
  cases w
  · simp only [output, Bool.false_eq_true, if_false, eval_add, eval_mul, eval_C]
    rcases eq_or_lt_of_le ha with he | hpa
    · have hpb : 0 < b := by linarith
      simpa [← he] using mul_pos hpb h.1
    · exact add_pos_of_pos_of_nonneg (mul_pos hpa h.2) (mul_nonneg hb h.1.le)
  · simp only [output, if_true, eval_add, eval_mul, eval_C, eval_X]
    exact add_pos_of_pos_of_nonneg (mul_pos (hw rfl) h.2)
      (mul_nonneg hb (mul_nonneg hx h.1.le))

/-- For every register program and legal exit, every complex root is negative real. -/
theorem output_roots_negative {c p a b : ℝ} (hc : 0 < c) (hp : 0 < p)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : 0 < a+b) (xs : List Bool)
    (w : Bool) (hw : w = true → 0 < a) {z : ℂ} (hroot : ev z (output c p a b xs w) = 0) :
    z.im = 0 ∧ z.re < 0 := by
  have hu := fun (t : ℂ) => output_upper_ne hc hp ha hb hab xs w hw (z := t)
  have hi : z.im = 0 := by
    rcases lt_trichotomy z.im 0 with h | h | h
    · have hpos : 0 < (star z : ℂ).im := by change 0 < -z.im; linarith
      exact False.elim (hu (star z) hpos (by rw [ev_conj, hroot, star_zero]))
    · exact h
    · exact False.elim (hu z h hroot)
  refine ⟨hi, ?_⟩
  by_contra! hge
  have he : z = (z.re : ℂ) := Complex.ext (by simp) (by simpa using hi)
  have hn := output_positive hc hp ha hb hab xs w hw hge
  rw [he] at hroot
  have hv : (((output c p a b xs w).eval z.re : ℝ) : ℂ) = 0 := by
    change (output c p a b xs w).eval₂ Complex.ofRealHom
      (Complex.ofRealHom z.re) = 0 at hroot
    rw [eval₂_at_apply] at hroot
    exact hroot
  exact hn.ne' (by exact_mod_cast hv)

end SingleLamination

#print axioms SingleLamination.output_roots_negative
#print axioms SingleLamination.corridor_good
#print axioms SingleLamination.corridor_positive
#print axioms SingleLamination.ordinary_exit
#print axioms SingleLamination.weighted_exit
