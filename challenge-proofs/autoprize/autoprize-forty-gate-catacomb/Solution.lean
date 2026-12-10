import Spec
import Std

open Autoprize

private theorem followIff (d e : Nat) :
    PK2VmmFsFsAtomicRename5Follow d = some e ↔ d < 40 ∧ e = d + 1 := by
  by_cases h : d < 40
  · simp [PK2VmmFsFsAtomicRename5Follow, h, eq_comm]
  · simp [PK2VmmFsFsAtomicRename5Follow, h]

theorem solution : Autoprize.Statement := by
  intro d e h
  obtain ⟨hb, he⟩ := (followIff d e).mp h
  omega

#print axioms solution
