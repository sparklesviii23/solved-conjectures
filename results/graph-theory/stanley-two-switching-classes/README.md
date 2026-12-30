# Exact switching-deck reconstruction for two sixteen-vertex switching classes

**Verified for two explicit classes; full conjecture open** · Scoped exact reconstruction result · Graph Theory · Verified 2026-12-02

Each of two explicit and distinct 16-vertex switching classes contains 2,816 graph isomorphism types. All have distinct single-vertex switching decks within their class. This finite result does not settle the general conjecture.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Source manuscript](PAPER.md)

Question posed by Richard P. Stanley in [Reconstruction from Vertex-Switching](https://doi.org/10.1016/0095-8956(85)90078-4), Journal of Combinatorial Theory, Series B (1985), Section 1, vertex-switching reconstruction problem.

## Project and follow-up

- [Start with the original conjecture and read the research updates in order](../../../research/stanley-switching/README.md).
- [All-orders mixed two-/four-site theorem](mixed-small-orbits/README.md): a separate written proof and exact supporting checks for a restricted symmetry class.

- [All-orders mixed 2-group theorem](mixed-two-group-orbits/PAPER.md): no size cap on even orbits.

- [Mixed residual actions](mixed-residual-actions/README.md): further structural exclusions beyond 2-group images, with a supporting exact replay.

## Statement

For each of the two Seidel seeds given in the paper, every graph in its switching class is determined up to isomorphism by its single-vertex switching deck, with card multiplicities retained.

## What each part rests on

| Part of the proof | Evidence |
|---|---|
| Isomorphism and deck reduction to a signed cube quotient | Written proof |
| Signed symmetry group and complete deck enumeration for both seeds | Exact computation |
| Supporting finite facts stated in Proof.lean | Lean kernel |

## Verification

Lean 4.19.0 (core and Std, no Mathlib) compiles every module with warnings as errors. Lean scope: supporting finite facts only.

```text
'StanleyTwoClasses.both_seeds_preserved' depends on axioms: [propext]
```

The Python checker verifies the full signed groups and exhaustively separates 2,816 deck signatures for each seed. Lean kernel-checks preservation of both seeds by the twelve symmetry actions. Its separate full deck replay runs via #eval, not as a kernel-certified theorem.

Review status: Not externally refereed; no priority claim.

## Reproduce

From the repository root:

```sh
bash results/graph-theory/stanley-two-switching-classes/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
