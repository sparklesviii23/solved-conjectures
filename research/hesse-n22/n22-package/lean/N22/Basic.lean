/-
N22 · Basic definitions.

Paper correspondence (n22-package/paper):
* `N22.Measurement`        — Definition `def:measurement`
* `N22.depol`              — Definition `def:depolarization`
* `N22.colProj`, `N22.lbm` — Definition `def:labelled-basis`
* `N22.Sim`                — Definition `def:simulation`
* `N22.UniversalAt`        — the statement `v_d ≥ v` (Definition `def:universal-visibility`)

Effects are complex `d × d` matrices. Outcome sets are arbitrary finite types.
Labels may repeat, and labels may be unused.
-/
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.UnitaryGroup
import Mathlib.Analysis.Convex.Combination
import Mathlib.Analysis.Complex.Basic

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

/-- Complex `d × d` matrices. -/
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

/-- A measurement (POVM) on `ℂ^d` with a finite outcome type `Ω`:
positive semidefinite effects that sum to the identity. -/
structure Measurement (d : ℕ) (Ω : Type*) [Fintype Ω] where
  eff : Ω → Mat d
  psd : ∀ a, (eff a).PosSemidef
  sum_eq : ∑ a, eff a = 1

/-- Depolarization `D_v(X) = v X + (1 - v) tr(X) I / d`. -/
noncomputable def depol (d : ℕ) (v : ℝ) (X : Mat d) : Mat d :=
  (v : ℂ) • X + ((((1 - v) / d : ℝ)) : ℂ) • (X.trace • (1 : Mat d))

/-- The rank-one projector onto column `j` of `U`. -/
def colProj {d : ℕ} (U : Mat d) (j : Fin d) : Mat d :=
  vecMulVec (fun r => U r j) (star fun r => U r j)

/-- The labelled-basis measurement of the columns of `U` with label map `l`:
effect `a` is the sum of the column projectors whose label is `a`. -/
def lbm {d : ℕ} {Ω : Type*} [DecidableEq Ω] (U : Mat d) (l : Fin d → Ω) (a : Ω) : Mat d :=
  ∑ j ∈ Finset.univ.filter (fun j => l j = a), colProj U j

/-- All labelled-basis measurements (unitary `U`, arbitrary label map). -/
def LBMs (d : ℕ) (Ω : Type*) [DecidableEq Ω] : Set (Ω → Mat d) :=
  {F | ∃ U ∈ Matrix.unitaryGroup (Fin d) ℂ, ∃ l : Fin d → Ω, F = lbm U l}

/-- The projective-simulable set: the real convex hull of labelled-basis measurements. -/
def Sim (d : ℕ) (Ω : Type*) [DecidableEq Ω] : Set (Ω → Mat d) :=
  convexHull ℝ (LBMs d Ω)

/-- Universal projective simulability at visibility `v` in dimension `d`, i.e. `v_d ≥ v`:
for every finite outcome type and every measurement `E`, `D_v(E)` is projectively simulable. -/
def UniversalAt (d : ℕ) (v : ℝ) : Prop :=
  ∀ (Ω : Type) [Fintype Ω] [DecidableEq Ω] (E : Measurement d Ω),
    (fun a => depol d v (E.eff a)) ∈ Sim d Ω

end N22
