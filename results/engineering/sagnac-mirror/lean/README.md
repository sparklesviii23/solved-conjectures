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
