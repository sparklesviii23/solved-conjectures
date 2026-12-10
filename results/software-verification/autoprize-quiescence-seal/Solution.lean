import Spec
import Std

open Autoprize

private theorem sealed (s : PE2eDrainZeroLoss6Node) :
    PE2eDrainZeroLoss6Shutdown (PE2eDrainZeroLoss6Shutdown s) = PE2eDrainZeroLoss6Shutdown s := by
  cases s with
  | mk c f i =>
    simp [PE2eDrainZeroLoss6Shutdown, Nat.max_eq_left (Nat.le_max_right f c)]

theorem solution : Autoprize.Statement := by
  intro s
  exact ⟨rfl, Nat.le_max_right ..⟩

#print axioms solution
