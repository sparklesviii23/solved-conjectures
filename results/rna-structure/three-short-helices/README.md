# Three short helices suffice: designability of K3 RNA targets

**Proved** · Extension of the three-short-helix designability conjecture · RNA structure · Verified 2026-12-04

Every finite motif-free noncrossing target with no isolated pairs and at most three maximal length-two helices has a four-letter Watson–Crick word for which it is the unique maximum-pair compatible structure. The proof uses a computer-checked closure of two exact residue palettes modulo 2 and modulo 8, for arbitrary target size and helix lengths.

[Paper (PDF)](paper.pdf) · [LaTeX](paper.tex) · [Lean lemma](Proof.lean) · [Independent verifier](verify.py) · [Replay data](replay/full_certificate.json) · [Verification log](verification.txt) · [Replay script](verify.sh)

The motivating source is Ashutosh S. Jogalekar, *Designability of RNA Targets with Up to Two Length-2 Helices*, arXiv:2608.25194v1. This result extends the stated setting to at most three length-two helices: [source paper](https://arxiv.org/abs/2608.25194v1).

## Statement

Let $T$ be a finite noncrossing RNA secondary structure avoiding motifs $m_5$ and $m_{3\bullet}$. Assume $T$ has no maximal helix of length one and at most three maximal helices of length two; every other maximal helix has length at least three. In the four-letter Watson–Crick model, permit adjacent positions to pair and score a compatible structure by its number of pairs. Then there exists a word $w$ compatible with $T$ such that $T$ is the unique maximum-score compatible structure.

## Proof and verification scope

The paper gives the E/L/M tree grammar and induction for arbitrary target size and helix lengths. Its finite boundary-state closure uses correlated mod-2/mod-8 residue palettes. Two independent exact Python implementations check the closure; the checker included here is the referee implementation and does not import the proof-side checker.

The closure has 80 correlated states (3, 10, 20, and 47 by short-stack count), 2,031 constructor child tuples, 3,467 short/long transition inclusions, and 5,578 root/state cases, with zero uncovered roots. The Lean file formalizes the supporting residue-separation lemma only; it does not formalize the full closure or tree induction. Lean 4.34.0-rc1 reports no axioms for that lemma. The result has not been externally refereed.

## Reproduce

From the repository root:

```sh
bash results/rna-structure/three-short-helices/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
