import Std
namespace RookTriameter

abbrev Cell := Fin 5 × Fin 5
def share (a b : Cell) : Prop := a.1 = b.1 ∨ a.2 = b.2
def edge (a b : Cell) : Bool := decide (a ≠ b ∧ (a.1 = b.1 ∨ a.2 = b.2))
def cells : List Cell := (List.finRange 5).flatMap fun i => (List.finRange 5).map fun j => (i,j)
def degree (v : Cell) := (cells.filter (edge v)).length

theorem regular_eight : ∀ a : Fin 5, ∀ b : Fin 5, degree (a,b) = 8 := by decide
theorem clique_neighborhood_pair (v a b c : Cell)
    (ha : share v a) (hb : share v b) (hc : share v c) :
    share a b ∨ share a c ∨ share b c := by
  unfold share at *
  grind

/-- Two cells are equal, adjacent, or joined by two genuine edges. -/
theorem at_most_two (a b : Cell) :
    a = b ∨ edge a b = true ∨
    (edge a (a.1,b.2) = true ∧ edge (a.1,b.2) b = true) := by
  obtain ⟨i,j⟩ := a
  obtain ⟨k,l⟩ := b
  revert i j k l
  decide

abbrev diag (i : Fin 5) : Cell := (i,i)
theorem diagonal_separated (i j : Fin 5) (d : i ≠ j) :
    diag i ≠ diag j ∧ edge (diag i) (diag j) = false := by
  refine ⟨fun h => d (congrArg Prod.fst h), ?_⟩
  simp [edge, diag, d]

def IsCover {k : Nat} (f : Cell → Fin k) :=
  ∀ a b, f a = f b → share a b
theorem five_suffice : IsCover (fun x : Cell => x.1) :=
  fun _ _ h => Or.inl h

private theorem collision : ∀ a b c d e : Fin 4,
    a=b ∨ a=c ∨ a=d ∨ a=e ∨ b=c ∨ b=d ∨ b=e ∨ c=d ∨ c=e ∨ d=e := by decide
theorem four_impossible (f : Cell → Fin 4) : ¬ IsCover f := by
  intro valid
  have H := collision (f (diag 0)) (f (diag 1)) (f (diag 2)) (f (diag 3)) (f (diag 4))
  rcases H with h|h|h|h|h|h|h|h|h|h <;> have bad := valid _ _ h <;> revert bad <;> unfold share <;> decide

theorem gap : ¬ (5 + 2 ≤ 2 + 2 + 2) := by decide
#print axioms regular_eight
#print axioms clique_neighborhood_pair
#print axioms at_most_two
#print axioms diagonal_separated
#print axioms five_suffice
#print axioms four_impossible
#print axioms gap
end RookTriameter
