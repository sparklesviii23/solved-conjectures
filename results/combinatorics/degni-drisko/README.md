# Degni–Drisko all-length research manuscript and verification package

**Original question.** Does the original reverse binary reflected Gray-order predecessor rule in Conjecture 3.12 hold at every length, with its proper odd-primitive-power exception?

**Source:** [Degni–Drisko 2007](https://doi.org/10.37236/926)

**Research thread:** [Research thread #15](https://github.com/sparklesviii23/solved-conjectures/issues/15).

The target is the original 2007 Conjecture 3.12 for reverse binary reflected Gray order, at every length, with the proper odd-primitive-power predecessor exception. This is not a prime-length-only or rotation-invariant approximation.

## What was checked

- The written argument, including the imported local reflection proof, was independently audited in two nonoverlapping passes. The key necessary quantifier was made explicit: the exceptional endpoint is deleted by exactly one **admissible** window, not merely by a unique maximal one. The weaker reading has a concrete counterexample. The actual first-entry calculation establishes the stronger condition.
- Three standalone Lean 4.36.0 files passed with `--trust=0`. They give an exact executable statement of the original conjecture with two kernel-proved small lengths, the Gray-rank Hamming step, and the final reflection argument with scale/separation proofs under its explicit coverage hypotheses.
- The 30-module companion project passed native Lean 4.36.0. Its generalized `reflection_gap` and `gap_hamming_one` do not assume prime length. They do take the stated Tiozzo input, maximal-window disjointness, and local deletion properties as explicit arguments. The written manuscript establishes their applicability. The checked declarations use only the standard Lean axioms, with no sorryAx.
- Independent finite replays check 1,402,934 ordinary gaps and 1,178 exactly-one-window exceptional gaps through length 25, plus 427,614 direct comparisons with the original finite prefix-order interval definition. These are diagnostic evidence, not mathematical proofs for all sizes.

The paper is in `manuscript/` (PDF and editable LaTeX). The audits are in `audit/`; comparison scripts and exact outputs are in `replay/`. This version includes the final in-project written audit; it has not been externally refereed. Do not describe the conjecture as fully formalized in Lean: the complete necklace-to-window connection is written mathematics, not a compiled theorem proving the scope-lock declaration.

## Standalone replay

Use Lean 4.36.0; no Mathlib is needed for these three files:

```bash
bash lean/standalone/check.sh
```

The pinned companion project is separate. Its patch modifies the previous public odd-prime code, credits that prior work, and moves primality out of the local geometry. See `lean/refactor/README.md` for project-level dependencies and replay.

## Latest written audit

PASS08-INDEPENDENT-ASSEMBLY.md independently checks the assembled all-length argument. The revised PDF includes the exact unsigned-period and dummy-containment justification. Archived Lean outputs check supporting parts, not the complete written argument; no new Lean kernel run was performed for this revision. No priority is claimed.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
