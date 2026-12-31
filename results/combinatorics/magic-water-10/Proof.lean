import Std

namespace MagicWater
set_option maxHeartbeats 10000000
set_option maxRecDepth 20000

def grid : Array Nat := #[
    1,  40,  67,  63,  84,  85,  57,  70,  34,   4,
   50,  68,  15,  96,  25,  23,  92,  16,  71,  49,
   66,   7,  99,  32,  48,  44,  28, 100,  12,  69,
   59,  89,  35,  30,  43,  33,  38,  29,  87,  62,
   86,  10,  37,  39,  52,  64,  26,  47,  88,  56,
   58,  90,  27,  24,  60,  46,  22,  98,   8,  72,
   73,   5,  94,  45,  18,  19,  95,  13,  82,  61,
   54,  77,  42,  91,  17,  97,  11,  31,   6,  79,
   55,  78,  14,   9,  93,  20,  83,  21,  81,  51,
    3,  41,  75,  76,  65,  74,  53,  80,  36,   2]

def spill : Array Nat := #[
    1,  40,  67,  63,  84,  85,  57,  70,  34,   4,
   50,  68,  67,  96,  84,  84,  92,  70,  71,  49,
   66,  66,  99,  84,  84,  84,  84, 100,  69,  69,
   59,  89,  84,  84,  84,  84,  84,  84,  87,  62,
   86,  84,  84,  84,  84,  84,  84,  84,  88,  56,
   58,  90,  84,  84,  84,  84,  84,  98,  72,  72,
   73,  73,  94,  84,  84,  84,  95,  79,  82,  61,
   54,  77,  75,  91,  84,  97,  79,  79,  79,  79,
   55,  78,  75,  75,  93,  74,  83,  79,  81,  51,
    3,  41,  75,  76,  65,  74,  53,  80,  36,   2]

def steps : Array Nat := #[
    0,   0,   0,   0,   0,   0,   0,   0,   0,   0,
    0,   1,   1,   1,   1,   2,   1,   1,   1,   0,
    0,   1,   2,   3,   2,   3,   4,   2,   1,   0,
    0,   1,   5,   4,   3,   4,   5,   6,   1,   0,
    0,   7,   6,   5,   4,   5,   6,   7,   1,   0,
    0,   1,   7,   6,   5,   6,   7,   2,   1,   0,
    0,   1,   2,   7,   6,   7,   4,   3,   1,   0,
    0,   1,   2,   3,   7,   2,   3,   2,   1,   0,
    0,   1,   1,   2,   1,   1,   1,   3,   1,   0,
    0,   0,   0,   0,   0,   0,   0,   0,   0,   0]

def cells := List.range 100
def side := List.range 10
def height (i : Nat) := grid[i]!
def level (i : Nat) := spill[i]!
def rank (i : Nat) := steps[i]!
def edge (i : Nat) : Bool :=
  i < 10 || i >= 90 || i % 10 == 0 || i % 10 == 9

def adjacent (i : Nat) : List Nat :=
  (if i >= 10 then [i-10] else []) ++ (if i < 90 then [i+10] else []) ++
  (if i % 10 > 0 then [i-1] else []) ++ (if i % 10 < 9 then [i+1] else [])

def magic : Bool :=
  grid.size == 100 && cells.all (fun i => grid.toList.contains (i+1)) &&
  side.all (fun r => (side.map (fun c => height (10*r+c))).sum == 505) &&
  side.all (fun c => (side.map (fun r => height (10*r+c))).sum == 505) &&
  (side.map (fun i => height (11*i))).sum == 505 &&
  (side.map (fun i => height (9*i+9))).sum == 505

theorem normalMagic : magic = true := by decide +kernel

-- A path using cells of height at most z, with its endpoints included.
inductive Escape (z : Nat) : Nat → Prop where
  | boundary (i) (hi : i < 100) (he : edge i) (h : height i ≤ z) : Escape z i
  | next (i j) (hi : i < 100) (hj : j ∈ adjacent i) (h : height i ≤ z)
      (rest : Escape z j) : Escape z i

def localOK (i : Nat) : Bool :=
  decide (height i ≤ level i) &&
  (decide (level i ≤ height i) ||
    (adjacent i).all fun j => decide (level i ≤ level j)) &&
  (if edge i then decide (level i ≤ height i)
   else (adjacent i).any fun j =>
     decide (j < 100 ∧ level j ≤ level i ∧ rank j < rank i))

theorem checked : cells.all localOK = true := by decide +kernel

theorem localFacts (i : Nat) (hi : i < 100) :
    height i ≤ level i ∧
    (level i ≤ height i ∨ ∀ j ∈ adjacent i, level i ≤ level j) ∧
    (if edge i then level i ≤ height i
     else ∃ j ∈ adjacent i, j < 100 ∧ level j ≤ level i ∧ rank j < rank i) := by
  have h := List.all_eq_true.mp checked i (List.mem_range.mpr hi)
  by_cases b : edge i <;>
    simp [localOK, b, and_assoc, List.all_eq_true, List.any_eq_true] at h ⊢ <;> exact h

theorem characterization (z i : Nat) (hi : i < 100) :
    Escape z i ↔ level i ≤ z := by
  constructor
  · intro path
    induction path with
    | boundary i hi he h =>
      have b := (localFacts i hi).2.2
      rw [ite_eq_left he] at b
      exact Nat.le_trans b h
    | next i j hi hj h _ ih =>
      rcases (localFacts i hi).2.1 with h₁ | h₂
      · exact Nat.le_trans h₁ h
      · exact Nat.le_trans (h₂ j hj) (ih (by
          simp [adjacent] at hj
          omega))
  · suffices ∀ n k : Nat, rank k < n → k < 100 → level k ≤ z → Escape z k from
      this (rank i + 1) i (Nat.lt_succ_self _) hi
    intro n
    induction n with
    | zero => intro k hk; omega
    | succ n ih =>
      intro k hk hkn h
      have f := localFacts k hkn
      have h₀ := Nat.le_trans f.1 h
      by_cases he : edge k
      · exact .boundary k hkn he h₀
      · have d := f.2.2
        rw [ite_eq_right he] at d
        obtain ⟨j,hj,hjn,hl,hr⟩ := d
        exact .next k j hkn hj h₀ (ih j (by omega) hjn (Nat.le_trans hl h))

def volume := (cells.map fun i => level i - height i).sum

theorem retention : volume = 2272 ∧ 2267 < volume := by decide +kernel

end MagicWater
#print axioms MagicWater.normalMagic
#print axioms MagicWater.checked
#print axioms MagicWater.localFacts
#print axioms MagicWater.characterization
#print axioms MagicWater.retention
