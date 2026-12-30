# Lean 4 arithmetic companion

`ResidueAndDyadic.lean` proves the arithmetic used after the manuscript supplies independently switchable graph gadgets. It is standalone and imports only Lean, not Mathlib.

Verified with the [Lean v4.11.0 Linux release](https://github.com/leanprover/lean4/releases/tag/v4.11.0). Use `./check.sh` with Lean 4.11.0 on your PATH, or `LEAN_BIN=/path/to/lean ./check.sh`. See `verification.txt` for the actual kernel output and source SHA-256.

| Declaration | What Lean checked |
|---|---|
| `threeArcShifts`, `splitPortBlock`, `sameArmBlock` | Arc and theta identities that produce a signed shift congruent to +2. |
| `chooseEvenGap`, `twoResidues`, `prefixResidue` | Parity adjustment, coverage modulo the bulk shift, and the resulting sum over any chosen prefix of eligible blocks. |
| `enoughResidueBlocks` | Counting arithmetic once the assumed bucket and group size bounds hold. |
| `hitExactTarget`, `hitExactTargetWithOddSwitch` | Matching the target with a bounded signed residue prefix plus a bulk multiple, with or without an available odd switch. |
| `dyadicHalfOpen`, `evenProgressionHasDyadic` | Existence in a half-open dyadic window, and in the step-two progression whose even endpoints obey the stated span bound. |

There is no graph model in this file. It does **not** verify that graph gadgets exist, can be routed disjointly, or that non-backtracking mixing and trace-length concentration deliver a closing path. It does **not** verify the fixed-gap expander theorem or settle general Erdős–Gyárfás. No placeholder or user-defined axiom is used; the dependency audit reports only Lean’s standard axioms (propext, Classical.choice, Quot.sound).

## Graph statements (no graph proof)

`GraphStatements.lean` elaborates statement definitions for both graph results without asserting them. It defines finite simple labelled graphs, cubicity, vertex deletion and 3-connectivity, edge expansion, dyadic cycles, and polylogarithmic avoidance. Fixed rational expansion thresholds and polynomial powers of \(1+\log_2 n\) give cofinal threshold/budget formulations of the paper's asymptotic targets. Re-running `./check.sh` checks both source files.

## Credit and reuse

If you use this material, please credit Vlad-Andrei Pomirleanu and cite the [result](../) and the specific file or revision you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../../README.md#ledger)
