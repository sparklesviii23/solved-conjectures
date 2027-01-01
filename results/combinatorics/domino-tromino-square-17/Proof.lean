import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace DominoTromino

/- An upper bound for completion counts indexed by remaining area. -/
theorem areaBound (f : Nat → Nat)
    (small : f 0 ≤ 1 ∧ f 1 ≤ 3 ∧ f 2 ≤ 9 ∧ f 3 ≤ 27)
    (step : ∀ m, f (m+4) ≤ 2 * f (m+2) + 4 * f (m+1) + f m) (n : Nat) :
    f n ≤ 3^n := by
  suffices h : f n ≤ 3^n ∧ f (n+1) ≤ 3^(n+1) ∧
      f (n+2) ≤ 3^(n+2) ∧ f (n+3) ≤ 3^(n+3) from h.1
  induction n with
  | zero => exact small
  | succ n ih =>
    refine ⟨ih.2.1, ih.2.2.1, ih.2.2.2, ?_⟩
    change f (n+4) ≤ 3^(n+4)
    have estimate := step n
    simp only [Nat.pow_succ] at ih ⊢
    omega

abbrev Ledger := List (Nat × Nat)

def agrees (x : Nat) : Ledger → Bool
  | [] => true
  | (p,v) :: ps => (x % p == v) && agrees x ps

def span : Ledger → Nat
  | [] => 1
  | (p,_) :: ps => Nat.lcm p (span ps)

theorem span_divides {x y : Nat} {ps : Ledger}
    (hx : agrees x ps = true) (hy : agrees y ps = true) :
    span ps ∣ x - y := by
  induction ps with
  | nil => exact Nat.one_dvd _
  | cons pair ps ih =>
    rcases pair with ⟨p,v⟩
    simp only [agrees, Bool.and_eq_true, beq_iff_eq] at hx hy
    exact Nat.lcm_dvd
      (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq (hx.1.trans hy.1.symm)))
      (ih hx.2 hy.2)

theorem unique {x y top : Nat} {ps : Ledger} (hx : x ≤ top)
    (rx : agrees x ps = true) (hy : y ≤ top) (ry : agrees y ps = true)
    (large : top < span ps) : x = y := by
  have a := Nat.eq_zero_of_dvd_of_lt (span_divides rx ry) (by omega)
  have b := Nat.eq_zero_of_dvd_of_lt (span_divides ry rx) (by omega)
  omega

set_option maxHeartbeats 2000000
set_option maxRecDepth 8192

def count : Nat := 33577340650414416275610102035360931411175096849334225918733977693960

def upper : Nat := 3 ^ 289

def primaryResidues : Ledger := [
  (2305843009213693951, 1447969788294311607),
  (2305843009213693949, 2213226071821163208),
  (2305843009213693947, 136521799755909440),
  (2305843009213693945, 2135517461162213940),
  (2305843009213693943, 1292815489821576663),
  (2305843009213693939, 306216531444579742),
  (2305843009213693937, 162582467253383686),
  (2305843009213693933, 575302475978505353)]

theorem primaryUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x primaryResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

def independentResidues : Ledger := [
  (1152921504606846973, 626548922436205545),
  (1152921504606846971, 94099349717423414),
  (1152921504606846967, 672813251115940645),
  (1152921504606846959, 363690067667694278),
  (1152921504606846941, 752681919976868199),
  (1152921504606846937, 731368108893813235),
  (1152921504606846929, 564415453607053697),
  (1152921504606846917, 129376853553813205)]

theorem independentUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x independentResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

end DominoTromino

#print axioms DominoTromino.areaBound
#print axioms DominoTromino.primaryUnique
#print axioms DominoTromino.independentUnique
