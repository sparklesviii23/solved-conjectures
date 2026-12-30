# Lean source

`TetrahedralLOCC.lean` is a Mathlib source certificate for the exact integer
Bloch-vector identities. Run `lake env lean TetrahedralLOCC.lean` in a
compatible Mathlib project. The file includes axiom-report commands.

The full LOCC-optimality theorem is the handwritten proof in
[`paper.md`](../paper.md), not a claim of end-to-end formalization.
This environment had neither Lean nor Elan, so the source was not
compiled or kernel-checked here. The independent symbolic replay is
not a substitute for kernel verification.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
