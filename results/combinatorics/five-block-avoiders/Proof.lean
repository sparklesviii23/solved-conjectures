import Std
/- Reindex the classified non-star words of fixed length by three cuts in
   [0,n). The permutation classification is an external theorem; see README.
   Std only. No axioms or placeholders. -/
namespace FiveBlock

structure Param (n : Nat) where
  r : Nat
  t : Nat
  d : Nat
  h : Nat
  hr : 1 ≤ r
  hd : 1 ≤ d
  hdt : d ≤ t
  hn : r + t + h + 1 = n

structure Cuts (n : Nat) where
  i : Nat
  j : Nat
  k : Nat
  hij : i < j
  hjk : j < k
  hkn : k < n

def encode {n} (p : Param n) : Cuts n := by
  obtain ⟨r,t,d,h,hr,hd,hdt,hn⟩ := p
  exact ⟨r-1, r+d-1, r+t, by omega, by omega, by omega⟩

def decode {n} (c : Cuts n) : Param n := by
  obtain ⟨i,j,k,hij,hjk,hkn⟩ := c
  exact ⟨i+1, k-(i+1), j-i, n-(k+1), by omega, by omega, by omega, by omega⟩

theorem decode_encode {n} (p : Param n) : decode (encode p) = p := by
  cases p with
  | mk r t d h hr hd hdt hn =>
    simp only [decode, encode, Param.mk.injEq]
    omega

theorem encode_decode {n} (c : Cuts n) : encode (decode c) = c := by
  cases c with
  | mk i j k hij hjk hkn =>
    simp only [decode, encode, Cuts.mk.injEq]
    omega

-- Choosing k elements of n, by the Pascal recursion.
def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => choose n k + choose n (k+1)

-- Explicit enumeration of all k-element selections of [0,n) as decreasing
-- lists. Split on inclusion of the greatest available element n.
def choices : Nat → Nat → List (List Nat)
  | _, 0 => [[]]
  | 0, _+1 => []
  | n+1, k+1 => ((choices n k).map (n :: ·)) ++ choices n (k+1)

theorem choices_length (n k : Nat) : (choices n k).length = choose n k := by
  induction n generalizing k with
  | zero => cases k <;> rfl
  | succ n ih =>
    cases k with
    | zero => rfl
    | succ k => simp [choices, choose, ih]

-- Add the unique star to the list of three-element choices.
theorem countedLength (n : Nat) :
    1 + (choices n 3).length = 1 + choose n 3 := by rw [choices_length]

#print axioms decode_encode
#print axioms encode_decode
#print axioms countedLength
end FiveBlock
