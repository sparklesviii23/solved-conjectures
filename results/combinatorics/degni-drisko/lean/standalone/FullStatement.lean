import Lean

/-! Scope lock for Degni–Drisko Conjecture 3.12. The definitions do not claim a proof. -/
namespace DegniDriskoAudit

/-- Words are stored as n low bits, with the leading bit at index n-1. -/
def rotateLeft (n w k : Nat) : Nat :=
  ((w <<< k) ||| (w >>> (n - k))) % (2 ^ n)

/-- Inverse reflected-Gray rank: the bitwise xor of all shifted suffixes. -/
def inverseRank (n w : Nat) : Nat :=
  (List.range n).foldl (fun a i => a ^^^ (w >>> i)) 0

def canonical (n w : Nat) : Prop :=
  w < 2 ^ n ∧ ∀ k : Fin n, inverseRank n (rotateLeft n w k) ≤ inverseRank n w

def primitive (n w : Nat) : Prop :=
  n > 0 ∧ ∀ k : Fin n, k.val ≠ 0 → rotateLeft n w k ≠ w

def weight (n w : Nat) : Nat :=
  ((List.range n).filter (fun i => w.testBit i)).length

/-- At least two copies of a strictly shorter primitive block of odd weight. -/
def oddPrimitivePower (n w : Nat) : Prop :=
  ∃ d : Fin n,
    d.val > 0 ∧ d.val ∣ n ∧
    canonical d.val (w % (2 ^ d.val)) ∧
    primitive d.val (w % (2 ^ d.val)) ∧
    weight d.val w % 2 = 1 ∧
    ∀ i : Fin n, w.testBit i.val = w.testBit (i.val % d.val)

def adjacentCanonical (n a b : Nat) : Prop :=
  canonical n a ∧ canonical n b ∧
  inverseRank n b < inverseRank n a ∧
  ∀ c : Fin (2 ^ n), canonical n c →
    ¬ (inverseRank n b < inverseRank n c ∧ inverseRank n c < inverseRank n a)

def hamming (n a b : Nat) : Nat := weight n (a ^^^ b)

/-- A single-bit xor measured in the word has Hamming distance one. -/
theorem hamming_one_of_one_hot (n a b k : Nat) (hk : k < n)
    (hx : a ^^^ b = 2 ^ k) : hamming n a b = 1 := by
  rw [hamming, hx]
  induction n with
  | zero => omega
  | succ n ih =>
      unfold weight at ih ⊢
      rw [List.range_succ, List.filter_append]
      by_cases h : k = n
      · subst k
        have hnil : (List.range n).filter (fun i => (2 ^ n).testBit i) = [] := by
          apply List.filter_eq_nil_iff.mpr
          intro i hi
          have hni : n ≠ i := by have := List.mem_range.mp hi; omega
          simp [hni]
        rw [hnil]
        simp
      · have hkn : k < n := by omega
        have hlast : [n].filter (fun i => (2 ^ k).testBit i) = [] := by simp [h]
        rw [hlast, List.append_nil]
        exact ih hkn

#print axioms DegniDriskoAudit.hamming_one_of_one_hot

def DegniDrisko : Prop :=
  ∀ n : Nat, n > 0 → ∀ a b : Nat,
    adjacentCanonical n a b → ¬ oddPrimitivePower n a → hamming n a b = 1

instance (n w : Nat) : Decidable (canonical n w) := by
  unfold canonical
  infer_instance

instance (n w : Nat) : Decidable (primitive n w) := by
  unfold primitive
  infer_instance

instance (n w : Nat) : Decidable (oddPrimitivePower n w) := by
  unfold oddPrimitivePower
  infer_instance

instance (n a b : Nat) : Decidable (adjacentCanonical n a b) := by
  unfold adjacentCanonical
  infer_instance

/-- Direct checks for the first two lengths; not a substitute for induction. -/
theorem lengths_one_and_two :
    (∀ a b : Fin 2, adjacentCanonical 1 a b →
      ¬ oddPrimitivePower 1 a → hamming 1 a b = 1) ∧
    (∀ a b : Fin 4, adjacentCanonical 2 a b →
      ¬ oddPrimitivePower 2 a → hamming 2 a b = 1) := by
  decide

#print axioms DegniDriskoAudit.lengths_one_and_two

-- Sanity checks for rank orientation and bit indexing.
theorem sample_conditions :
    inverseRank 3 4 = 7 ∧ inverseRank 3 5 = 6 ∧ hamming 3 4 5 = 1 := by
  decide

end DegniDriskoAudit
