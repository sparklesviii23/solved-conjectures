# Paper log: Erdős–Fajtlowicz I_4

- **2026-12-10.** Paper drafted from `results/graph-theory/erdos-fajtlowicz-i4` in sparklesviii23/solved-conjectures (README, Proof.md, LOG.md, lean/BlowUp.lean, verify.py). Style: impersonal, ASD-STE100-style sentences, technical.
- **Additions over Proof.md.** Explicit constants in the seed lemma (Markov bound `u^{-1/4}/3`, independent-set bound `u^{-1}`), explicit `n_0 = max(h+m, ⌊2(a+h)/ε⌋+1)`, induced-embedding induction written out, scope remark against Erdős–Pach Theorem 4 (`I_{⌈log n⌉}` forces degree `n/3`).
- **References checked against source PDFs** (renyi.hu archive): Erdős 1979 (Ann. NYAS 319, 177–187, §1); Erdős–Pach 1985 (p. 308, definition of `I_k` = exactly k vertices, lower bound `n^{1-1/k}`); Erdős 1984 §11 (`f(n;3,l) ≥ cn` for some `l>3`); Pach 1981. Carter arXiv:2611.38718v2 metadata checked via arXiv API.
- **Replay (local, 2026-12-10).** `bash verify.sh` on Lean 4.19.0 arm64-apple-darwin: PASS, 4551 witness lifts; axioms `propext`, `Quot.sound`, `Classical.choice` only. The Lean file keeps the seed and host inputs as explicit hypotheses.
- **Build.** `tectonic -X compile main.tex` (XeTeX; mono font Menlo via fontspec). 6 pages, no overfull boxes.
