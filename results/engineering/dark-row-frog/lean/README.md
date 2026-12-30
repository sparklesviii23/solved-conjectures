# Lean algebraic support

The pinned Lean release is v4.19.0, with the matching Mathlib release.
From this directory run `lake update` and `lake build` in an environment
with Elan and access to the dependency. No Lean, Lake, or Elan executable
was available in the authoring environment; this source has not been
compiled or kernel-verified here. It formalizes only the binary
two-term choice (including the canceled central summand) and the
alternating-sign gate identity, not the root-flip or parity arguments.
