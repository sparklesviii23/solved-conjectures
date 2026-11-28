import Lean

/-!
# Arithmetic companions to the Erdős–Gyárfás expander proof candidate

These theorems check only the finite arithmetic of signed residue-block
switches, centering, and dyadic intervals. There is no graph or probability
model in this file. In particular it is not a Lean proof of the manuscript's
cubic-expander theorem or of the full conjecture.
-/

namespace EG64

/-- The sum of the three signed complementary-arc shifts on a circle. -/
theorem threeArcShifts (c a b f : Int) (h : a + b + f = c) :
    (c - 2*a) + (c - 2*b) + (c - 2*f) = c := by omega

/-- Pair two split-port shifts whose signatures differ by a multiple of d. -/
theorem splitPortBlock (d x y q : Int) (h : x - y = d*q) :
    (1 + x) + (1 - y) = 2 + d*q := by omega

/-- In the same-arm case, the combined shift is congruent to 2.
Here `D1+D2+D3` is the reference sum of the three complementary-arc
shifts; `D'1,D'2,D'3` are supplied by three matched copies. -/
theorem sameArmBlock (d D1 D2 D3 D1' D2' D3' c q1 q2 q3 : Int)
    (h : D1 + D2 + D3 = c + 1)
    (h1 : D1' - D1 = d*q1)
    (h2 : D2' - D2 = d*q2)
    (h3 : D3' - D3 = d*q3) :
    D1' + D2' + D3' + (1 - c) = 2 + d*(q1 + q2 + q3) := by
  rw [Int.mul_add d (q1+q2) q3, Int.mul_add d q1 q2]
  omega

/-- A prescribed odd-shift switch can make any base discrepancy even. -/
theorem chooseEvenGap (gap p : Int) (hp : p % 2 = 1) :
    ∃ a : Int, (a = 0 ∨ a = p) ∧ (gap - a) % 2 = 0 := by
  by_cases h : gap % 2 = 0
  · exact ⟨0, Or.inl rfl, by omega⟩
  · exact ⟨p, Or.inr rfl, by omega⟩

/-- With d−1 independent +2 residue blocks, their sum can match any
target modulo odd d, or any even target modulo even d. The returned s
counts how many of those blocks to toggle. -/
theorem twoResidues (d t : Int) (hd : 0 < d)
    (hparity : d % 2 = 1 ∨ t % 2 = 0) :
    ∃ s j : Int, 0 ≤ s ∧ s < d ∧ t = 2*s + d*j := by
  let r : Int := t % d
  let q : Int := t / d
  have hd0 : d ≠ 0 := by omega
  have hr0 : 0 ≤ r := Int.emod_nonneg t hd0
  have hrd : r < d := Int.emod_lt_of_pos t hd
  have ht : r + d*q = t := Int.emod_add_ediv t d
  by_cases hre : r % 2 = 0
  · exact ⟨r/2, q, by omega, by omega, by omega⟩
  · by_cases hdo : d % 2 = 1
    · have hrs : (r + d) % 2 = 0 := by omega
      refine ⟨(r+d)/2, q-1, by omega, by omega, ?_⟩
      rw [Int.mul_sub, Int.mul_one]
      omega
    · have hte : t % 2 = 0 := hparity.resolve_left hdo
      have hde : d = 2*(d/2) := by omega
      have hm : d*q = 2*((d/2)*q) := calc
        d*q = (2*(d/2))*q := congrArg (fun x : Int => x*q) hde
        _ = 2*((d/2)*q) := Int.mul_assoc 2 (d/2) q
      omega

/-- Sum the first s entries of a list of signed shifts. -/
def sumPrefix : Nat → List Int → Int
  | 0, _ => 0
  | _, [] => 0
  | s+1, v :: tail => v + sumPrefix s tail

/-- Any prefix of blocks supplies its intended residue, even if the
actual signed shift is negative or much larger than its residue. -/
theorem prefixResidue (d : Int) (blocks : List Int) (s : Nat)
    (hs : s ≤ blocks.length)
    (h : ∀ v ∈ blocks, ∃ q : Int, v = 2 + d*q) :
    ∃ q : Int, sumPrefix s blocks = 2*((s : Int)) + d*q := by
  induction blocks generalizing s with
  | nil =>
    have hz : s = 0 := by simpa using hs
    subst s
    exact ⟨0, by simp [sumPrefix]⟩
  | cons v tail ih =>
    cases s with
    | zero => exact ⟨0, by simp [sumPrefix]⟩
    | succ s =>
      have hl : s ≤ tail.length := Nat.le_of_succ_le_succ hs
      have hv : ∃ q : Int, v = 2 + d*q := h v (by simp)
      have hh : ∀ w ∈ tail, ∃ q : Int, w = 2 + d*q := by
        intro w hw
        exact h w (by simp [hw])
      obtain ⟨q1, hq1⟩ := hv
      obtain ⟨q2, hq2⟩ := ih s hl hh
      refine ⟨q1+q2, ?_⟩
      simp only [sumPrefix, Int.ofNat_succ, Int.mul_add, Int.mul_one]
      omega

/-- Exact assembly. `gap` is target minus the base-length sum,
`bulk` counts the available d-switches, and `R` bounds the absolute
real shift of each eligible residue prefix. The two margin inequalities
leave room for either sign of that prefix shift. -/
theorem hitExactTarget (d gap R bulk : Int) (blocks : List Int)
    (hd : 0 < d) (hc : d ≤ ((blocks.length : Int)) + 1)
    (hparity : d % 2 = 1 ∨ gap % 2 = 0)
    (hblocks : ∀ v ∈ blocks, ∃ q : Int, v = 2 + d*q)
    (hbudget : ∀ s ≤ blocks.length, -R ≤ sumPrefix s blocks ∧ sumPrefix s blocks ≤ R)
    (hlow : R ≤ gap) (hhigh : gap ≤ d*bulk - R) :
    ∃ s : Nat, s ≤ blocks.length ∧
      ∃ j : Int, 0 ≤ j ∧ j ≤ bulk ∧ gap = sumPrefix s blocks + d*j := by
  obtain ⟨s, k, hs0, hsd, hgap⟩ := twoResidues d gap hd hparity
  let S : Nat := s.toNat
  have hSc : (S : Int) = s := Int.toNat_of_nonneg hs0
  have hS : S ≤ blocks.length := by omega
  obtain ⟨q, hq⟩ := prefixResidue d blocks S hS hblocks
  have heq : gap - sumPrefix S blocks = d*(k-q) := by
    rw [Int.mul_sub]
    omega
  obtain ⟨hb0, hb1⟩ := hbudget S hS
  have hmin : 0 ≤ d*(k-q) := by omega
  have hmax : d*(k-q) ≤ d*bulk := by omega
  have hmin' : d*0 ≤ d*(k-q) := by simpa using hmin
  refine ⟨S, hS, k-q, Int.le_of_mul_le_mul_left hmin' hd,
    Int.le_of_mul_le_mul_left hmax hd, ?_⟩
  omega

/-- If the parity adjustment has a separately reserved budget P, one
odd-shift switch connects the parity constraint to exact assembly. -/
theorem hitExactTargetWithOddSwitch (d gap R P bulk p : Int) (blocks : List Int)
    (hd : 0 < d) (hc : d ≤ (blocks.length : Int) + 1)
    (hpOdd : p % 2 = 1) (hpLo : -P ≤ p) (hpHi : p ≤ P)
    (hblocks : ∀ v ∈ blocks, ∃ q : Int, v = 2 + d*q)
    (hbudget : ∀ s ≤ blocks.length, -R ≤ sumPrefix s blocks ∧ sumPrefix s blocks ≤ R)
    (hlow : R + P ≤ gap) (hhigh : gap ≤ d*bulk - (R + P)) :
    ∃ a : Int, (a = 0 ∨ a = p) ∧
      ∃ s : Nat, s ≤ blocks.length ∧
        ∃ j : Int, 0 ≤ j ∧ j ≤ bulk ∧ gap = a + sumPrefix s blocks + d*j := by
  obtain ⟨a, ha, hEven⟩ := chooseEvenGap gap p hpOdd
  have haLo : -P ≤ a := by cases ha <;> omega
  have haHi : a ≤ P := by cases ha <;> omega
  obtain ⟨s, hs, j, hjLo, hjHi, heq⟩ :=
    hitExactTarget d (gap-a) R bulk blocks hd hc (Or.inr hEven)
      hblocks hbudget (by omega) (by omega)
  exact ⟨a, ha, s, hs, j, hjLo, hjHi, by omega⟩

/-- The arithmetic behind bucketing gadgets: at most d+3d³ may be
left incomplete, and complete groups use at most four gadgets each. -/
theorem enoughResidueBlocks (d placed unfinished completed : Nat)
    (hplaced : 3*d^3 + 5*d ≤ placed)
    (hleft : unfinished ≤ d + 3*d^3)
    (htotal : placed ≤ unfinished + 4*completed) :
    d ≤ completed := by omega

/-- A crude exponent witness used to search an interval of powers of two. -/
theorem leTwoPow (n : Nat) : n ≤ 2^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ]
    have hp : 0 < 2^n := Nat.pow_pos (by decide : 0 < 2)
    omega

/-- There is a dyadic length in any half-open interval [n,2n) with n>0. -/
theorem dyadicHalfOpen (n : Nat) (hn : 0 < n) :
    ∃ k : Nat, n ≤ 2^k ∧ 2^k < 2*n := by
  have aux : ∀ u : Nat, n ≤ 2^u → ∃ k : Nat, n ≤ 2^k ∧ 2^k < 2*n := by
    intro u
    induction u with
    | zero =>
      intro h
      refine ⟨0, h, ?_⟩
      simp only [Nat.pow_zero]
      omega
    | succ u ih =>
      intro h
      by_cases h' : n ≤ 2^u
      · exact ih h'
      · refine ⟨u+1, h, ?_⟩
        rw [Nat.pow_succ]
        omega
  exact aux n (leTwoPow n)

/-- A positive-exponent power of two is an even natural number. -/
theorem twoPowEven (k : Nat) (hk : 1 ≤ k) :
    ∃ a : Nat, 2^k = 2*a := by
  cases k with
  | zero => omega
  | succ j =>
    refine ⟨2^j, ?_⟩
    rw [Nat.pow_succ, Nat.mul_comm]

/-- The sharp interval shortcut for an even progression used in the
two-shore sumset argument. Here the output explicitly includes the index
in the step-two progression, not just the interval bounds. -/
theorem evenProgressionHasDyadic (m M : Nat) (hm : 4 ≤ m)
    (hme : ∃ a : Nat, m = 2*a) (hM : 2*m - 4 ≤ M) :
    ∃ k s : Nat, 2 ≤ k ∧ 2^k = m + 2*s ∧ 2^k ≤ M := by
  obtain ⟨a, ha⟩ := hme
  have aux : ∀ u : Nat, m ≤ 2^u → ∃ k : Nat, 2 ≤ k ∧ m ≤ 2^k ∧ 2^k ≤ M := by
    intro u
    induction u with
    | zero =>
      intro hu
      simp only [Nat.pow_zero] at hu
      omega
    | succ u ih =>
      intro hu
      by_cases h' : m ≤ 2^u
      · exact ih h'
      · have hpos : 1 ≤ u := by
          cases u with
          | zero => simp only [Nat.zero_add, Nat.pow_one] at hu; omega
          | succ j => omega
        obtain ⟨b, hb⟩ := twoPowEven u hpos
        refine ⟨u+1, by omega, hu, ?_⟩
        rw [Nat.pow_succ, hb]
        omega
  obtain ⟨k, hk, hmk, hkM⟩ := aux m (leTwoPow m)
  obtain ⟨b,hb⟩ := twoPowEven k (by omega)
  refine ⟨k,b-a,hk,?_,hkM⟩
  omega

end EG64

#print axioms EG64.threeArcShifts
#print axioms EG64.splitPortBlock
#print axioms EG64.sameArmBlock
#print axioms EG64.chooseEvenGap
#print axioms EG64.twoResidues
#print axioms EG64.prefixResidue
#print axioms EG64.hitExactTarget
#print axioms EG64.dyadicHalfOpen
#print axioms EG64.evenProgressionHasDyadic
#print axioms EG64.hitExactTargetWithOddSwitch
#print axioms EG64.enoughResidueBlocks
