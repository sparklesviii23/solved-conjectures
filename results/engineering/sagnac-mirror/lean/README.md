# Lean companion

This source formalizes the differential and algebraic identities underpinning
the scalar Sagnac theorem. It does not formalize the retraced-arc argument,
existence or uniqueness for the switched ODE, or the compact-prior stability
theorem. See the paper for those arguments.

With elan installed, from this directory run:

```sh
lake update
lake exe cache get
lake build
```

The toolchain and mathlib are pinned to v4.19.0. No Lean compiler was available
in the authoring environment, so this source is **not reported as kernel-checked**.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
