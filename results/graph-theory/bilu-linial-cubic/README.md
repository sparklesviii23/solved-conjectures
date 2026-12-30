# An exact arithmetic replay of Xu’s cubic counterexample to the Bilu–Linial signing conjecture

**Original question.** Does every finite connected simple cubic graph admit an edge signing whose signed adjacency spectrum lies in the interval from −2√2 to 2√2?

**Source:** [Linial 2006](https://doi.org/10.1007/s00493-006-0029-7)

**Research thread:** [Research thread #2](https://github.com/sparklesviii23/solved-conjectures/issues/2).

**Disproved** · Literature disproof with exact arithmetic replay · Graph theory · Verified 2026-11-30

Xu's connected simple cubic graph has signed adjacency spectral radius greater than 2√2 for every edge signing. This entry replays the seed and amplification arithmetic.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)

Question posed by Yonatan Bilu, Nathan Linial in [Lifts, discrepancy and nearly optimal spectral gap](https://doi.org/10.1007/s00493-006-0029-7), Combinatorica 26, 495–519 (2006), Conjecture 3.1.

## Statement

There exists a finite connected simple 3-regular graph such that for every assignment of ±1 to its edges the spectral radius of its signed adjacency matrix is strictly greater than $2\sqrt{2}$.

## What each part rests on

| Part of the proof | Evidence |
|---|---|
| Cubic graph construction and spectral contradiction for every signing | Written proof following Xu’s construction and amplification argument |
| Tree response, both seed signs, and the 61-step amplification | Exact rational computation checked by the Lean kernel and independently replayed in Python |

## Verification

Lean 4.34.0-rc1 (Lean core) compiles every module with warnings as errors. Lean scope: finite rational tree, seed and amplification calculations.

```text
'BiluLinialReplay.treeCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
'BiluLinialReplay.seedCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
'BiluLinialReplay.amplificationCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Lean and leanchecker replay three arithmetic certificates. An independent Python program checks both seed signs and all 61 threshold updates.

Review status: Arithmetic replay; graph and spectral proof in the paper.

## Reproduce

From the repository root:

```sh
bash results/graph-theory/bilu-linial-cubic/verify.sh
```

[Back to the catalog](../../../README.md)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
