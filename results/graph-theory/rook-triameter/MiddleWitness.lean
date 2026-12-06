import Std
namespace MiddleTriameter

abbrev V := Fin 15
def endpoints (i : V) : Nat × Nat :=
  #[(0,5),(1,6),(2,7),(3,8),(4,9),(0,1),(0,2),(0,3),
    (0,4),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)][i.val]!
def share (a b : V) : Prop :=
  (endpoints a).1 = (endpoints b).1 ∨ (endpoints a).1 = (endpoints b).2 ∨
  (endpoints a).2 = (endpoints b).1 ∨ (endpoints a).2 = (endpoints b).2
def edge (a b : V) : Bool :=
  decide (a ≠ b ∧ ((endpoints a).1 = (endpoints b).1 ∨ (endpoints a).1 = (endpoints b).2 ∨
  (endpoints a).2 = (endpoints b).1 ∨ (endpoints a).2 = (endpoints b).2))
def degree (a : V) := ((List.finRange 15).filter (edge a)).length

set_option maxRecDepth 8192
set_option maxHeartbeats 0

theorem degree_check : ∀ a : V, degree a = (if a.val < 5 then 4 else 8) := by decide
theorem no_claw (v a b c : V) (ha : share v a) (hb : share v b) (hc : share v c) :
    share a b ∨ share a c ∨ share b c := by
  unfold share at *
  grind
theorem at_most_two : ∀ a b : V,
    a = b ∨ edge a b = true ∨
      ((List.finRange 15).any fun c => edge a c && edge c b) = true := by decide

def IsCover {k : Nat} (f : V → Fin k) := ∀ a b, f a = f b → share a b
def color (v : V) : Fin 5 := ⟨(endpoints v).1 % 5, Nat.mod_lt _ (by decide)⟩
theorem five_suffice : IsCover color := by
  change ∀ a b : V, color a = color b → _
  unfold share
  decide
def leaf (i : Fin 5) : V := ⟨i.val, Nat.lt_trans i.isLt (by decide)⟩
theorem leaves_independent : ∀ i j : Fin 5, i ≠ j → ¬ share (leaf i) (leaf j) := by
  unfold share
  decide
private theorem collision : ∀ a b c d e : Fin 4,
    a=b ∨ a=c ∨ a=d ∨ a=e ∨ b=c ∨ b=d ∨ b=e ∨ c=d ∨ c=e ∨ d=e := by decide
theorem four_impossible (f : V → Fin 4) : ¬ IsCover f := by
  intro valid
  have H := collision (f (leaf 0)) (f (leaf 1)) (f (leaf 2)) (f (leaf 3)) (f (leaf 4))
  rcases H with h|h|h|h|h|h|h|h|h|h <;> exact leaves_independent _ _ (by decide) (valid _ _ h)
theorem gap : ¬ (5 + 2 ≤ 2 + 2 + 2) := by decide

#print axioms degree_check
#print axioms no_claw
#print axioms at_most_two
#print axioms five_suffice
#print axioms leaves_independent
#print axioms four_impossible
#print axioms gap
end MiddleTriameter
