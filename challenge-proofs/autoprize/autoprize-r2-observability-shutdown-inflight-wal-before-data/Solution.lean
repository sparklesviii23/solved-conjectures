import Spec

open Autoprize

theorem solution : Autoprize.Statement := by
  intro p f g h₁ h₂
  simp [PShutdownInflight1CanFlushPage] at *
  omega

#print axioms solution
