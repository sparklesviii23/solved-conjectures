import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace ProjectivePlane

/- The doubled row is a cycle. The two boundary tests connect the ends
   of the two paths in opposite directions. -/
def legal : Bool → List Bool → Prop
  | _, [] => True
  | p, q :: t => (p && q) = false ∧ legal q t

def lastBit : Bool → List Bool → Bool
  | p, [] => p
  | _, q :: t => lastBit q t

theorem joinPaths (p : Bool) (x y : List Bool) :
    legal p (x ++ y) ↔ legal p x ∧ legal (lastBit p x) y := by
  induction x generalizing p with
  | nil => simp [legal, lastBit]
  | cons q t ih => simp only [List.cons_append, legal, ih, lastBit, and_assoc]

theorem lastJoin (p : Bool) (x y : List Bool) :
    lastBit p (x ++ y) = lastBit (lastBit p x) y := by
  induction x generalizing p with
  | nil => rfl
  | cons q t ih => exact ih q

def cyclic (p : Bool) (x : List Bool) : Prop :=
  legal p x ∧ (lastBit p x && p) = false

theorem pairCycle (p q : Bool) (x y : List Bool) :
    cyclic p (x ++ q :: y) ↔
      (legal p x ∧ ((lastBit p x && q) = false ∧ legal q y)) ∧
      (lastBit q y && p) = false := by
  rw [cyclic, joinPaths, lastJoin]
  rfl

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

def count : Nat := 1633133830484380222855853258283891533865681907019179

def upper : Nat := 4181 ^ 17

def primaryResidues : Ledger := [
  (2305843009213693951, 670782182471109980),
  (2305843009213693949, 37097749763332497),
  (2305843009213693947, 1711713592946844037),
  (2305843009213693945, 1082943693594256704)]

theorem primaryUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x primaryResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

def independentResidues : Ledger := [
  (1152921504606846973, 244099980329004013),
  (1152921504606846971, 144396219585866472),
  (1152921504606846967, 1127397402837579257),
  (1152921504606846961, 946234921132730228)]

theorem independentUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x independentResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

end ProjectivePlane

#print axioms ProjectivePlane.pairCycle
#print axioms ProjectivePlane.primaryUnique
#print axioms ProjectivePlane.independentUnique
