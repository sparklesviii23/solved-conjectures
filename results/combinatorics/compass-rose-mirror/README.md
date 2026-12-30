# Compass-Rose Mirror

**Proved.** [Conjecture 15 in Ary Shaviv's arXiv preprint](https://arxiv.org/pdf/2110.05416#page=21) asks which operations, formed by a fixed permutation of cells and a fixed global permutation of arrow directions, preserve the double-rooted digraph up to isomorphism for **every** board of a given odd size $n\ge3$. Only the identity and the physical reflection across the main diagonal do so.

[Proof](PROOF.md) · [Exact small-board check](verify.py) · [Results and updates](RESEARCH-LOG.md)

Replay: `python3 verify.py`. The finite checks are not needed for the all-size proof. This does not classify arbitrary pairs of isomorphic boards. The title is a descriptive nickname, not the original name. No earlier resolution surfaced in our search; no priority or peer-review claim.

**Separate follow-up:** [Question 16 has a negative answer](../compass-rose-sink-switch/README.md), even allowing any one-cell isomorphism-preserving change.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
