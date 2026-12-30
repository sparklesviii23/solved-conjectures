# Lean companion

This is supporting Lean 4 source, not a formalization of any asymptotic
claim. It states the exact triangular remainder and tilt lemmas and
includes small cycle-count examples. It uses Lean core only.

Reproduce from this directory with the pinned toolchain:

```sh
lean -DwarningAsError=true RiedelCycles.lean
```

The Lean compiler was unavailable in the publishing environment and the
release download did not complete. This file was not kernel-checked
here. The manuscript and exact Python replay do not depend on it.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
