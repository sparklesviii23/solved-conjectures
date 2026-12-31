import Std

/- A score is the sum of future hits over a finite set of compatible words.
   The two continuations of a guess can be chosen independently. The
   predicates below describe the sets of attainable integer scores. -/
namespace Guessing

def Optimum (S : Nat → Prop) (n : Nat) : Prop :=
  S n ∧ ∀ z, S z → z ≤ n

variable {ι : Type}

def Achievable (count : ι → Nat) (yes no : ι → Nat → Prop) (z : Nat) : Prop :=
  ∃ i x y, yes i x ∧ no i y ∧ z = count i + x + y

/-- Optimal branch totals and an attaining first action give the exact
    optimum for one more step, including attainability of the total. -/
theorem bellman (count vh vm : ι → Nat) (yes no : ι → Nat → Prop)
    (hy : ∀ i, Optimum (yes i) (vh i)) (hn : ∀ i, Optimum (no i) (vm i))
    (i : ι) (best : ∀ j, count j + vh j + vm j ≤ count i + vh i + vm i) :
    Optimum (Achievable count yes no) (count i + vh i + vm i) := by
  constructor
  · exact ⟨i, vh i, vm i, (hy i).1, (hn i).1, rfl⟩
  · rintro _ ⟨j, x, y, hx, hy', rfl⟩
    exact Nat.le_trans (Nat.add_le_add (Nat.add_le_add_left ((hy j).2 x hx) _)
      ((hn j).2 y hy')) (best j)

/-- Numeric normalization conditional on the computed root score. -/
theorem reduced :
    1654950536484954684 * 45735706696680000 =
      548828480360160000 * 137912544707079557 ∧
    Nat.gcd 137912544707079557 45735706696680000 = 1 := by
  decide

end Guessing

#print axioms Guessing.bellman
#print axioms Guessing.reduced
