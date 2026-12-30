# Lean source

`TetrahedralLOCC.lean` is a Mathlib source certificate for the exact integer
Bloch-vector identities. Run `lake env lean TetrahedralLOCC.lean` in a
compatible Mathlib project. The file includes axiom-report commands.

The full LOCC-optimality theorem is the handwritten proof in
[`paper.md`](../paper.md), not a claim of end-to-end formalization.
This environment had neither Lean nor Elan, so the source was not
compiled or kernel-checked here. The independent symbolic replay is
not a substitute for kernel verification.
