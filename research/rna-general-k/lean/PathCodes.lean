import FaceLabels
import AddressAudit

open RNA TieAudit AddressAudit FaceLabels
namespace PathCodes

def atRad (b : Bool) (r : ℕ) : ℤ := if b then -(r : ℤ) else r

@[simp] theorem abs_atRad (b : Bool) (r : ℕ) : (atRad b r).natAbs = r := by
  cases b <;> simp [atRad]

theorem radius_inj {b : Bool} {j k : ℕ} (h : atRad b j = atRad b k) : j = k := by
  simpa only [abs_atRad] using congrArg Int.natAbs h

-- Paths are stored from the current face back towards the root.
def lev : List Nucleotide → ℤ
  | [] => 0
  | x :: xs => lev xs + nucleotideWeight x

def hist (t : ℤ) : List Nucleotide → ℤ
  | [] => 0
  | x :: xs => hist t xs + (if lev xs = t then charge x else 0)

def code (b : Bool) : List Digit → List Nucleotide
  | [] => []
  | d :: ds => advance b :: prependGray d (code b ds)

@[simp] theorem lev_pre (d : Digit) (xs : List Nucleotide) :
    lev (prependGray d xs) = lev xs := by
  cases d <;> simp [prependGray, lev]

theorem hist_pre (t : ℤ) (d : Digit) (xs : List Nucleotide) :
    hist t (prependGray d xs) = hist t xs + (if lev xs = t then d.value else 0) := by
  cases d <;> simp [prependGray, Digit.value, hist, charge]

@[simp] theorem lev_code (b : Bool) (ds : List Digit) : lev (code b ds) = atRad b ds.length := by
  induction ds with
  | nil => cases b <;> simp [code,lev,atRad]
  | cons d ds ih =>
    simp only [code,lev,lev_pre,ih,List.length_cons]
    cases b <;> simp [atRad,advance]
    omega

theorem hist_step (b : Bool) (t : ℤ) (d : Digit) (ds : List Digit) :
    hist t (code b (d::ds)) =
      hist t (code b ds) + (if atRad b ds.length = t then d.value else 0) := by
  cases b <;> simp [code,hist,hist_pre,advance,charge]

theorem hist_high (b : Bool) (ds : List Digit) (j : ℕ) (hj : ds.length ≤ j) :
    hist (atRad b j) (code b ds) = 0 := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    have h : ¬ atRad b ds.length = atRad b j := fun e => by
      have := radius_inj e
      simp only [List.length_cons] at hj
      omega
    rw [hist_step, ite_eq_right h, add_zero, ih (by simpa using Nat.le_of_succ_le hj)]

theorem digits_inj {b : Bool} {xs ys : List Digit} (len : xs.length = ys.length)
    (agree : ∀ j < xs.length, hist (atRad b j) (code b xs) = hist (atRad b j) (code b ys)) :
    xs = ys := by
  induction xs generalizing ys with
  | nil => simpa using len.symm
  | cons d ds ih =>
    cases ys with
    | nil => simp at len
    | cons e es =>
      have l : ds.length = es.length := by simpa using len
      have last := agree ds.length (by simp)
      rw [hist_step, hist_step, ← l, ite_eq_left rfl, hist_high _ _ _ le_rfl,
        hist_high _ _ _ l.ge] at last
      have de : d = e := by cases d <;> cases e <;> simp_all [Digit.value]
      have rest : ds = es := by
        apply ih l
        intro j hj
        have h := agree j (by simp; omega)
        have ne : atRad b ds.length ≠ atRad b j := fun eq => (Nat.ne_of_gt hj) (radius_inj eq)
        simpa only [hist_step, ← l, ite_eq_right ne, add_zero] using h
      rw [de,rest]

theorem code_inj {b c : Bool} {xs ys : List Digit}
    (h : lev (code b xs) = lev (code c ys))
    (eq : ∀ t : ℤ, t.natAbs < (lev (code b xs)).natAbs →
      hist t (code b xs) = hist t (code c ys)) :
    code b xs = code c ys := by
  have len : xs.length = ys.length := by
    simpa only [lev_code, abs_atRad] using congrArg Int.natAbs h
  by_cases zero : xs.length = 0
  · have x := List.length_eq_zero_iff.mp zero
    have y := List.length_eq_zero_iff.mp (len ▸ zero)
    simp [x,y,code]
  have bc : b = c := by
    simp only [lev_code, ← len] at h
    cases b <;> cases c <;> simp_all [atRad]
  subst c
  congr 1
  apply digits_inj (b := b) len
  intro j hj
  exact eq _ (by simpa only [lev_code, abs_atRad] using hj)

#print axioms code_inj
end PathCodes
