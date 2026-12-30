# Optimal fair traversal of the expanded Petersen graph

**Original question.** Does the expanded Petersen graph admit a fair collection of Hamiltonian paths, and what is its minimum size? The full Fair Traversal conjecture concerns a more general setting.

**Source:** [Gillibert's conjecture program](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert)

**Research thread:** [Research thread #12](https://github.com/sparklesviii23/solved-conjectures/issues/12).

**Exact finite result.** The triangle expansion of the Petersen graph has an optimal fair traversal of 45 distinct Hamiltonian paths, counted up to reversal. Each of the 45 edges occurs 29 times. Any nonempty fair multiset has size a positive multiple of 45, even with repetitions.

The note also proves: when the internal and matching edges of a regular clique expansion are each transitive under base automorphisms, the expansion is fair if and only if its base admits a Hamiltonian path. That generalization has a written proof. This entry does not resolve [Gillibert’s general Fair Traversal conjecture](https://lefttosolve.com/programs/Conjectures%20of%20Luc%20Gillibert), and makes no priority claim.

- [Paper (PDF)](paper.pdf) and [LaTeX source](paper.tex)
- [Lean 4 proof](Proof.lean)
- [Compact certificate](certificate.json) and [independent Python checker](verify.py)
- [Verification record](verification.txt)

From this directory, run:

```sh
python3 verify.py
lean Proof.lean
```

The Lean file uses only the pinned Lean toolchain's standard library. The finite certificate is tied to the two paths and nine permutations in the paper. The universal lower bound includes the double-counting argument for an arbitrary nonempty fair list, not only the arithmetic inequality on the displayed example.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
