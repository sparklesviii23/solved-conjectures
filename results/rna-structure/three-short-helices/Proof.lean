import Std

/-!
Residue separation is the final logical step in the palette argument used in
paper.tex. The finite transfer certificate and arbitrary-tree induction are
replayed by verify.py and explained in the paper.
-/
namespace RNAC3

/-- If every leaf level lies in one residue palette and no gray level does,
then a leaf and a gray pair cannot share an integer level. -/
theorem residue_palette_separates
    (m : Int) (P : Int → Prop) (leafLevels grayLevels : List Int)
    (leaf_rule : ∀ ℓ, ℓ ∈ leafLevels → P (ℓ % m))
    (gray_rule : ∀ ℓ, ℓ ∈ grayLevels → ¬ P (ℓ % m)) :
    ∀ ℓ ∈ leafLevels, ∀ g ∈ grayLevels, ℓ ≠ g := by
  intro ℓ hℓ g hg equal
  subst g
  exact gray_rule ℓ hg (leaf_rule ℓ hℓ)

#print axioms residue_palette_separates

end RNAC3
