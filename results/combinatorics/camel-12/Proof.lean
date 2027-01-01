import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace CamelGraph

/- A camel edge preserves square color and changes row parity. -/
theorem camelParity (r c s d : Nat)
    (h : (((r + 1 = s ∨ s + 1 = r) ∧ (c + 3 = d ∨ d + 3 = c)) ∨
          ((r + 3 = s ∨ s + 3 = r) ∧ (c + 1 = d ∨ d + 1 = c)))) :
    (r + c) % 2 = (s + d) % 2 ∧ r % 2 ≠ s % 2 := by omega

def independent {α : Type} (edge : α → α → Prop) (s : α → Prop) : Prop :=
  ∀ u v, edge u v → s u → s v → False

theorem colorSplit {α : Type} (edge : α → α → Prop) (color : α → Bool)
    (h : ∀ u v, edge u v → color u = color v) (s : α → Prop) :
    independent edge s ↔
    ∀ b : Bool, independent edge (fun u => s u ∧ color u = b) := by
  constructor
  · intro hs b u v he hu hv
    exact hs u v he hu.1 hv.1
  · intro hs u v he hu hv
    exact hs (color v) u v he ⟨hu, h u v he⟩ ⟨hv, rfl⟩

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

def count : Nat := 2478664042604968600786756

def upper : Nat := 2 ^ 144

def primaryResidues : Ledger := [
  (2305843009213693951, 405693717501853257),
  (2305843009213693949, 405693717504003155),
  (2305843009213693947, 405693717506153053)]

theorem primaryUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x primaryResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

def independentResidues : Ledger := [
  (1152921504606846973, 405693717507228002),
  (1152921504606846971, 405693717511527798),
  (1152921504606846967, 405693717520127390)]

theorem independentUnique (x : Nat) (bound : x ≤ upper)
    (check : agrees x independentResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

end CamelGraph

#print axioms CamelGraph.camelParity
#print axioms CamelGraph.colorSplit
#print axioms CamelGraph.primaryUnique
#print axioms CamelGraph.independentUnique
