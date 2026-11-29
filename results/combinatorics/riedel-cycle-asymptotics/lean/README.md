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
