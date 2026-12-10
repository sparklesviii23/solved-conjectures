import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro l h
  have b : ¬ l ≤ 3 := by omega
  simp [PD2CompressGzipConcatCap5LayerOk, b]

#print axioms solution
