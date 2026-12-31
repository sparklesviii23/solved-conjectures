import Std

/- Completeness of the extension rule for a stable prefix.
   Specialize R to Moore adjacency on the integer lattice. -/
namespace Maze
variable {α : Type} (R : α → α → Prop)

def around (S : α → Prop) (x : α) := fun y => R x y ∧ S y

def three (U : α → Prop) : Prop :=
  ∃ a b c, a ≠ b ∧ a ≠ c ∧ b ≠ c ∧ U a ∧ U b ∧ U c ∧
    ∀ z, U z → z = a ∨ z = b ∨ z = c

def survives (U : α → Prop) : Prop :=
  (∃ z, U z) ∧ ∃ a b c d e : α, ∀ z, U z → z = a ∨ z = b ∨ z = c ∨ z = d ∨ z = e

def stable (S : α → Prop) : Prop :=
  (∀ x, S x → survives (around R S x)) ∧ (∀ x, ¬S x → ¬three (around R S x))

def separated (S T : α → Prop) : Prop :=
  ∀ x y, S x → T y → ¬R x y

-- Strictness excludes, in particular, a split into two stable unions of islands.
def noSplit (A : α → Prop) : Prop :=
  ∀ S T : α → Prop, (∃ x, S x) → (∃ x, T x) →
    (∀ x, A x ↔ S x ∨ T x) → (∀ x, S x → ¬T x) →
    separated R S T → stable R S → ¬stable R T

theorem extension (sym : ∀ x y, R x y → R y x)
    (A S : α → Prop) (hA : stable R A) (hs : stable R S) (strict : noSplit R A)
    (nonempty : ∃ x, S x) (proper : ∃ x, A x ∧ ¬S x) (sub : ∀ x, S x → A x) :
    (∃ x y, S x ∧ A y ∧ ¬S y ∧ R x y) ∨
    (separated R S (fun z => A z ∧ ¬S z) ∧
      ∃ x, ¬A x ∧ (∃ y, S y ∧ R x y) ∧ three (around R (fun z => A z ∧ ¬S z) x)) := by
  classical
  let T := fun z => A z ∧ ¬S z
  by_cases near : ∃ x y, S x ∧ A y ∧ ¬S y ∧ R x y
  · exact Or.inl near
  right
  have far : separated R S T := by
    intro x y hx hy hxy
    exact near ⟨x, y, hx, hy.1, hy.2, hxy⟩
  refine ⟨far, ?_⟩
  have union : ∀ x, A x ↔ S x ∨ T x := by
    intro x
    constructor
    · intro hx
      by_cases h : S x
      · exact Or.inl h
      · exact Or.inr ⟨hx,h⟩
    · exact fun h => h.elim (sub x) (fun u => u.1)
  have change (x : α) (h : ∀ y, S y → ¬R x y) : around R T x = around R A x := by
    funext y
    apply propext
    exact ⟨fun z => ⟨z.1,z.2.1⟩, fun z => ⟨z.1,z.2,fun hy => h y hy z.1⟩⟩
  have unstable := strict S T nonempty proper union (fun _ hx h => h.2 hx) far hs
  apply Classical.byContradiction
  intro absent
  apply unstable
  constructor
  · intro x hx
    rw [change x (fun y hy r => far y x hy hx (sym x y r))]
    exact hA.1 x hx.1
  · intro x nx ht
    have ns : ¬S x := by
      intro hx
      obtain ⟨a,_,_,_,_,_,ha,_⟩ := ht
      exact far x a hx ha.2 ha.1
    have na : ¬A x := fun h => nx ⟨h,ns⟩
    have no : ∀ y, S y → ¬R x y := fun y hy r => absent ⟨x, na, ⟨y,hy,r⟩, ht⟩
    rw [change x no] at ht
    exact hA.2 x na ht

#print axioms extension
end Maze
