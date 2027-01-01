import Std

/- The list of quotient cycles is certified by the exhaustive C++ scan.
   Here the periods and multiplicities are taken from its output. -/
namespace RuleThirty

structure Cycle where
  q : Nat
  rotations : Nat
  period : Nat
  word : Nat

def records : List Cycle := [
  ⟨1, 1, 1, 0x0⟩,
  ⟨491012, 38, 9329228, 0xe7c7c61f⟩,
  ⟨195, 19, 3705, 0x339b86737⟩,
  ⟨163270, 38, 6204260, 0x31db719f3⟩,
  ⟨425799, 38, 16180362, 0x63737e39f⟩,
  ⟨13, 19, 247, 0xccff999ff⟩,
  ⟨43321, 38, 823099, 0x38ee1d8db⟩,
  ⟨75361, 38, 2863718, 0x3e0330db⟩,
  ⟨5053, 38, 192014, 0x6671b77fb⟩,
  ⟨2839, 38, 107882, 0x1f3e0603⟩,
  ⟨1989, 38, 3978, 0x19be777e3⟩,
  ⟨7, 19, 133, 0xe3801c7⟩,
  ⟨63, 38, 1197, 0xf3245b⟩,
  ⟨592, 38, 11248, 0xfe7ad9⟩,
  ⟨208, 38, 3952, 0x45754cd⟩,
  ⟨2, 38, 38, 0x13493045⟩,
  ⟨55, 38, 2090, 0x134a08c9⟩,
  ⟨60, 38, 1140, 0x275aa7f5⟩,
  ⟨12, 38, 228, 0xbc7e0ebd⟩,
  ⟨2, 19, 38, 0xcc481989⟩,
  ⟨1, 38, 19, 0xecfe6127⟩,
  ⟨4, 38, 76, 0x1ca3ea165⟩,
  ⟨1, 2, 1, 0x1555555555⟩]

def wellFormed (c : Cycle) : Bool :=
  0 < c.q && 0 < c.rotations && 0 < c.period &&
  38 % c.rotations == 0 && c.period % c.q == 0 &&
  (c.q * c.rotations) % c.period == 0 && c.word < 2^38

def lifted (c : Cycle) : Nat := c.q * c.rotations

def labelled (c : Cycle) : Nat := lifted c / c.period

def periods : List Nat := records.map Cycle.period

set_option maxHeartbeats 2000000
set_option maxRecDepth 8192

theorem cycleTotals :
    records.length = 23 ∧ records.all wellFormed = true ∧
    (records.map lifted).sum = 45970484 ∧
    (records.map labelled).sum = 52 := by
  decide +kernel

theorem periodMaximum :
    16180362 ∈ periods ∧ (∀ p ∈ periods, p ≤ 16180362) := by
  constructor
  · decide +kernel
  · have h : periods.all (fun p => decide (p ≤ 16180362)) = true := by
      decide +kernel
    intro p hp
    exact of_decide_eq_true ((List.all_eq_true.mp h) p hp)

theorem necklaceCount :
    ((List.range 38).map (fun i => 2 ^ Nat.gcd 38 i)).sum = 38 * 7233642930 := by
  decide +kernel

#print axioms cycleTotals
#print axioms periodMaximum
#print axioms necklaceCount

end RuleThirty
