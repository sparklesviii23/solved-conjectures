import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace DoubleTotal

/- Open neighborhoods require two distinct witnesses on the other color. -/
def twice {α : Type} (edge : α → α → Prop) (s : α → Prop) (u : α) : Prop :=
  ∃ v w, v ≠ w ∧ edge u v ∧ edge u w ∧ s v ∧ s w

theorem colorSplit {α : Type} (edge : α → α → Prop) (color : α → Bool)
    (flip : ∀ u v, edge u v → color v = !color u) (s : α → Prop) :
    (∀ u, twice edge s u) ↔
    ∀ b : Bool, ∀ u, color u = b → twice edge (fun v => s v ∧ color v = !b) u := by
  constructor
  · intro hs b u hu
    obtain ⟨v,w,d,e,f,g,h⟩ := hs u
    subst b
    exact ⟨v,w,d,e,f,⟨g,flip u v e⟩,h,flip u w f⟩
  · intro hs u
    obtain ⟨v,w,d,e,f,g,h⟩ := hs (color u) u rfl
    exact ⟨v,w,d,e,f,g.1,h.1⟩

theorem forcedBelow (seen below : Nat) (bit : below ≤ 1) :
    2 ≤ seen + below ↔ 2 ≤ seen ∨ (seen = 1 ∧ below = 1) := by omega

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

def count : Nat := 1755653086078406715957521705558104024321

def upper : Nat := 2 ^ 196

def primaryResidues : Ledger := [
  (2305843009213693951, 895471253820164047),
  (2305843009213693949, 1825397218453263655),
  (2305843009213693947, 449480173872671956),
  (2305843009213693945, 1379406138505776846)]

theorem primaryUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x primaryResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

def independentResidues : Ledger := [
  (1152921504606846973, 914443156189224071),
  (1152921504606846971, 468452076241745189),
  (1152921504606846967, 729391420953666096),
  (1152921504606846961, 544339685718203221)]

theorem independentUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x independentResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

end DoubleTotal

#print axioms DoubleTotal.colorSplit
#print axioms DoubleTotal.forcedBelow
#print axioms DoubleTotal.primaryUnique
#print axioms DoubleTotal.independentUnique
