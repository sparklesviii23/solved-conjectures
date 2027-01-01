import Std

/- The upper bound is checked on all 2^11 inputs. The profile lemma verifies
   the arithmetic used for both possible target bits in the lower-bound search.
   The exhaustion of the seven groups is external. -/
namespace BinaryCover

def words : List Nat :=
  [0b00000000000, 0b00010001001, 0b00101010101, 0b00111011100,
   0b01001101011, 0b01011100010, 0b01100111110, 0b01110110111,
   0b10001001000, 0b10011000001, 0b10100011101, 0b10110010100,
   0b11000100011, 0b11010101010, 0b11101110110, 0b11111111111]

def weight : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, x => x % 2 + weight n (x / 2)

def distance (x y : Nat) := weight 11 (x ^^^ y)

theorem codeSize : words.length = 16 ∧ words.Nodup ∧ (∀ y ∈ words, y < 2048) := by
  refine ⟨rfl, by decide +kernel, ?_⟩
  have t : words.all (fun y => decide (y < 2048)) = true := by decide +kernel
  exact fun y hy => of_decide_eq_true (List.all_eq_true.mp t y hy)

set_option maxHeartbeats 6000000
set_option maxRecDepth 8192

def covered (x : Nat) := words.any (fun y => decide (distance x y ≤ 3))

theorem upperBound (x : Nat) (hx : x < 2048) : ∃ y ∈ words, distance x y ≤ 3 := by
  have all : (List.range 2048).all covered = true := by decide +kernel
  obtain ⟨y, hy, hit⟩ := List.any_eq_true.mp
    (show words.any (fun y => decide (distance x y ≤ 3)) = true from
      List.all_eq_true.mp all x (List.mem_range.mpr hx))
  exact ⟨y, hy, of_decide_eq_true hit⟩

def pack (a b c d : Nat) := a + 16*b + 256*c + 4096*d

theorem packedExtensions (a b c d i j k l : Nat)
    (hi : i ≤ a) (hj : j ≤ b) (hk : k ≤ c) (hl : l ≤ d)
    (ht : a+b+c+d ≤ 15) :
    (pack a b c d + 15 * pack i j k l) % 65536 =
      pack (a-i) (b-j+i) (c-k+j) (d-l+k) ∧
    (16 * pack a b c d - 15 * pack i j k l) % 65536 =
      pack i (j+a-i) (k+b-j) (l+c-k) := by
  unfold pack
  omega

#print axioms codeSize
#print axioms upperBound
#print axioms packedExtensions
end BinaryCover
