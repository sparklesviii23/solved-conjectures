import Std

/- The level bounds, the two exclusion estimates for five-sets, and the
   Kruskal--Katona shadow reduction are proved in the paper. These theorems
   check the numerical part of the upper bounds and isolate the only
   potential positive-shadow equality case. -/
namespace ForbiddenIntersections

-- a,b,c,d count sets of sizes 2 through 5, and lost counts excluded
-- sets of size at least 6. The last premise is Cauchy--Schwarz after
-- cancelling the positive multiplicity d.
theorem strictLossTwo (a b c d lost : Nat)
    (pa : a ≤ 36) (pb : b ≤ 12) (pc : c ≤ 14) (pd : d ≤ 21)
    (pos : 0 < a+b+c+d)
    (pairs : 2 ≤ a → 86 ≤ lost) (pair : 0 < a → 64 ≤ lost)
    (triple : 0 < b → 66 ≤ lost) (four : 0 < c → 36 ≤ lost)
    (five : 0 < d → 100*d ≤ lost*(10+4*(d-1))) :
    a+b+c+d < lost := by
  by_cases ha : 0 < a
  · have := pair ha
    by_cases h : 2 ≤ a
    · have := pairs h
      omega
    omega
  by_cases hb : 0 < b
  · have := triple hb
    omega
  by_cases hc : 0 < c
  · have := four hc
    omega
  have hd : 0 < d := by omega
  have x := five hd
  have h := Nat.mul_le_mul_left lost (show 10+4*(d-1) ≤ 90 by omega)
  omega

-- Minimum triple shadow for positive initial sizes of levels 5 to 9.
-- Only the entries through the largest relevant cap are needed.
def countAt (u : Nat) (xs : List Nat) := (xs.filter (fun x => decide (x ≤ u))).length

def b5 (u : Nat) := countAt u [10,16,19,20,20,20,26,29,30,30,30,33,34,34]
def b6 (u : Nat) := countAt u [20,30,34,35,35,35,35,45,49,50,50,50,50,54,55,55,55,55,
    56,56,56,56,56,56,56,56,56,56]
def b7 (u : Nat) := countAt u [35,50,55,56,56,56,56,56,71,76,77,77,77,77,77,77,82,
    83,83,83,83,83,84,84,84,84,84,84,84,84,84,84,84,84,84,84]
def b8 (u : Nat) := countAt u [56,77,83,84,84,84,84,84,84]
def b9 (u : Nat) := countAt u [84]

def caseI (u : Nat) :=
  u/4 + b5 u + min 19 (b6 u) + min 16 (b7 u) + min 5 (b8 u) + b9 u
def caseII (u : Nat) := b5 u + b6 u + min 26 (b7 u) + b8 u + b9 u
def caseIII (u : Nat) := b6 u + b7 u + b8 u + b9 u

def test (u : Nat) : Prop :=
  caseI u ≤ u ∧ (caseI u = u → u = 56) ∧ caseII u < u ∧ caseIII u < u

instance (u : Nat) : Decidable (test u) := by unfold test; infer_instance

set_option maxHeartbeats 3000000
theorem shadowBounds (u : Nat) (lo : 0 < u) (hi : u ≤ 84) : test u := by
  have tab : (List.range 84).all (fun i => decide (test (i+1))) = true := by decide +kernel
  obtain ⟨i,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show u ≠ 0 by omega)
  exact of_decide_eq_true (List.all_eq_true.mp tab i (List.mem_range.mpr (by omega)))

theorem equalityCaps :
    (56/4, b5 56, min 19 (b6 56), min 16 (b7 56), min 5 (b8 56), b9 56) =
    (14,14,19,8,1,0) := by decide +kernel

#print axioms strictLossTwo
#print axioms shadowBounds
#print axioms equalityCaps
end ForbiddenIntersections
