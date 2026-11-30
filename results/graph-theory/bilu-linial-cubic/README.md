# An exact arithmetic replay of Xu’s cubic counterexample to the Bilu–Linial signing conjecture

**Disproved** · Literature disproof with exact arithmetic replay · Graph theory · Verified 2026-11-30

Xu's connected simple cubic graph has signed adjacency spectral radius greater than 2√2 for every edge signing. This entry replays the seed and amplification arithmetic.

[PDF](paper.pdf) · [Lean](Proof.lean) · [Python](verify.py) · [Audit](verification.txt) · [TeX](paper.tex) · [Replay](verify.sh) · [Notes](notes/) · [Code and data](replay/)

Question posed by Yonatan Bilu, Nathan Linial in [Lifts, discrepancy and nearly optimal spectral gap](https://doi.org/10.1007/s00493-006-0029-7), Combinatorica 26 (2006), 495–519, Conjecture 3.1.

## Statement

There exists a finite connected simple 3-regular graph such that for every assignment of ±1 to its edges the spectral radius of its signed adjacency matrix is strictly greater than $2\sqrt{2}$.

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
