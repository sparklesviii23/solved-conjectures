# Maximum parsimony recovers every binary tree from its score-three characters at the sharp bound n ≥ 12

**Original question.** Is the reference tree the unique maximum-parsimony tree for its full alignment of characters of prescribed score k, once n ≥ 3k+3? The cataloged case is k=3.

**Source:** [Fischer 2024](https://doi.org/10.1007/s00026-024-00725-y)

**Research thread:** [Research thread #5](https://github.com/sparklesviii23/solved-conjectures/issues/5).

**Proved** · Sharp case of a conjecture · Phylogenetics · Verified 2026-11-27

For every n ≥ 12, a binary tree is the unique maximum-parsimony tree for the alignment of all its score-three characters. This is the k = 3 case of Fischer's Conjecture 2, at exactly the predicted bound.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)

Question posed by Mareike Fischer in [On the Correctness of Maximum Parsimony for Data with Few Substitutions in the NNI Neighborhood of Phylogenetic Trees](https://doi.org/10.1007/s00026-024-00725-y), Annals of Combinatorics (2024), Conjecture 2 ([arXiv:2403.01282](https://arxiv.org/abs/2403.01282)).

## Statement

Let $T \neq U$ be binary phylogenetic trees on the same $n \ge 12$ labelled leaves, and let $A_3(T)$ be the set of all binary characters with parsimony score exactly $3$ on $T$ (a character and its complement counted separately). Then

$$
\Delta_3(T,U) = \sum_{f \in A_3(T)} \bigl(\ell_U(f) - 3\bigr) > 0 .
$$

So $T$ is the unique maximum-parsimony tree for $A_3(T)$. The bound $n \ge 12 = 3k+3$ is the one in Fischer's Conjecture 2.

Also proved in the paper:

- For every k ≥ 1 and n ≥ 3k + 3, the conjecture holds for pairs that differ by re-pairing any number of disjoint pendant balanced quartets, with an exact generating function for the margin.

## What each part rests on

| Part of the proof | Evidence |
|---|---|
| Shared-cherry identity Δ₃(T,U) = Δ₃(T−y,U−y) + 2Δ₂(T−xy,U−xy) | Written proof; checked by verify.py on small trees |
| Pairs without a common cherry, n ≥ 22 | Written proof; integer inequalities rechecked by script |
| All reference shapes, 12 ≤ n ≤ 21 | Exact computation and per-shape counting certificates |
| One-tip bound, sorted-weight bound, cumulative crossing identity, quartet lemmas | Lean 4 kernel |

<picture><source media="(prefers-color-scheme: dark)" srcset="figure-dark.svg"><source media="(prefers-color-scheme: light)" srcset="figure-light.svg"><img src="figure-light.svg" alt="Every unlabelled reference shape on 12–21 leaves is certified. Each bar shows how the shapes at that size split across certificate tiers. The number on the right is the shape count." width="100%"></picture>

Every unlabelled reference shape on 12–21 leaves is certified. Each bar shows how the shapes at that size split across certificate tiers. The number on the right is the shape count.

Lean declaration in `Fischer` (one of the formalized lemmas)

```lean
theorem one_tip_bound (t : BinaryTree) (f g : Nat → Bool) (i : Nat)
    (same : ∀ j, j ≠ i → f j = g j) :
    parsimony t f ≤ parsimony t g + copies t i
```

## Verification

Lean 4.34.0-rc1 (core and Std, no Mathlib) compiles every module with warnings as errors. Lean scope: supporting lemmas.

```text
'Fischer.one_tip_bound' depends on axioms: [propext, Quot.sound]
'Fischer.no_single_tip_transport' depends on axioms: [propext, Quot.sound]
'Fischer.prefix_nonnegative' depends on axioms: [propext, Quot.sound]
'Fischer.prefix_positive_of_crossing' depends on axioms: [propext, Quot.sound]
'Fischer.lowest_weights_bound' depends on axioms: [propext, Quot.sound]
'Fischer.Quartet.root_unchanged' depends on axioms: [propext]
'Fischer.Quartet.changing_score_has_ambiguous_root' depends on axioms: [propext]
'Fischer.Quartet.increasing_coefficients_bound' depends on axioms: [propext, Quot.sound]
```

verify.py, written independently of the certificate programs, checks the shape counts, the shared-cherry identity (900 cases), the one-tip bound (112,128 flips), the unique-optimum construction (5,139 characters) and both quartet formulas. The certificate replay confirms coverage of all 44,561 reference shapes on 12–21 leaves with zero ties and zero losses, the large-n integer inequalities, and the pruning audit.

Review status: Not yet independently refereed.

## Reproduce

From the repository root:

```sh
bash results/phylogenetics/fischer-k3/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
