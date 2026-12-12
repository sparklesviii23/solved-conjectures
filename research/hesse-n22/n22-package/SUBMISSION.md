# Draft contribution for Open Quantum Problems N22 (not submitted)

**Status: draft for the repository owner's approval. Nothing has been posted upstream.** The owner must read it, decide whether to submit, and tick the two confirmation boxes personally. The headings below are the exact field labels of the live form `.github/ISSUE_TEMPLATE/contribution.yml` (upstream `main` at `a76caee`, read 2026-12-12; recheck before submitting).

Suggested issue title (form placeholder `[ID]: short description`):

> [N22]: Self-contained proofs of v₃ ≥ 141/200 and v₄ ≥ 3/5 (follow-up to #89), and v₃ ≥ 19/25

---

### Catalogue entry

N22

### Type of contribution

Partial progress

### Result

This is a follow-up to the closed issue #89 and to its [review](https://github.com/jpbruneton/open_quantum_problems/issues/89#issuecomment-7463309155). The review suggested a single self-contained write-up of the 141/200 and 3/5 proofs. The linked paper provides it and also proves a stronger qutrit bound.

Notation: for a finite POVM $E=(E_a)$ on $\mathbb C^d$ with effects of any rank, $D_v(E_a)=vE_a+(1-v)\operatorname{tr}(E_a)I/d$; $v^*(E)$ is the largest $v$ for which $D_v(E)$ is a convex mixture of projective measurements followed by classical post-processing; $v_d=\inf_E v^*(E)$ over all finite POVMs.

1. **Self-contained replacement for #89 (Part I of the paper).** Complete proofs of $v_3\ge 141/200$ and $v_4\ge 3/5$ in one contiguous block. The block states every inequality behind the 10 qutrit and 16 ququart rational profiles, with indexed tables, the cell counts (661 ququart cells, recounted from the data), and a worked example per family. It also proves the separate qutrit bound $v_3\ge 7/10$ that the ququart transfer applies on a three-dimensional complement, and it shows why both identity coefficients equal $1/10$. It explains the small-minimum cutoffs $7/20$ and $43/100$. Stale note titles ("0.59", "0.702") are corrected in a table. The scope of the ququart result is unchanged: every finite POVM on $\mathbb C^4$.
2. **Sub-target 2 settled — improved qutrit bound (Part II): $v_3\ge 19/25=0.76>0.75$** for every finite qutrit POVM, of any ranks and number of outcomes. The proof reduces a failure to at most nine rank-one contacts, sums 290 signed coefficients over ordered triples, and checks positive Gram blocks, conditional matrix squares over the seven completions of each ordered pair, signed transfers and exact error charges. The exact net margin is $14837787123729201/19703248369745920>0$ in certificate units. A second, independent coefficient set gives $1137500628808064973/1379227385882214400>0$. Separate certificates give $3/4$ and $151/200$. The #89 bounds are proved separately in Part I, not derived from 19/25.
3. **Other results, each with its exact scope (Parts III–IV).** A sharp bound for the polar objective, with equality exactly at Hesse configurations; local theorems and quantitative stability at the Hesse visibility $(1+4\cos(\pi/9))/6$; restricted bounds (few outcomes, jointly real inputs, contact-level conditions); and an independent derivation of the flagged-Hesse threshold $t_4$, with the same sextic as 0xVora (#67), who has priority. The polar and local results concern restricted objectives or neighbourhoods. They are not bounds on $v_3$.

**Relation to the entry.** The entry's residual lists as a sub-target "improve the explicit lower bound on $v_3$, for instance to $v_3\ge0.75$". The bound $v_3\ge19/25$ settles that sub-target. All results remain partial progress on N22 itself. The best proved bounds become $19/25\le v_3\le(1+4\cos(\pi/9))/6$ and $3/5\le v_4\le t_4$. Both optimality conjectures remain open. The remaining gaps are $0.76$ versus $0.79313$ for qutrits and $0.6$ versus $0.78233$ for ququarts.

### Fixed link to the source

https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/paper/n22-paper.pdf (paper, pinned to commit 6942ba616cf90121cd9fdc1a03f45f3bac40e99a; landing page with all links: https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/README.md)

### Lean formalization (optional)

https://github.com/sparklesviii23/solved-conjectures/blob/6942ba616cf90121cd9fdc1a03f45f3bac40e99a/research/hesse-n22/n22-package/lean — Lean `v4.34.0-rc1`, mathlib `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`, pinned by `lake-manifest.json`.

**Partial formalization; no headline bound is formalized.** Formalized without `sorry`, axioms limited to `propext`, `Classical.choice`, `Quot.sound` (`#print axioms` in CI):
- Definitions: `N22.Measurement`, `N22.depol`, `N22.lbm`, `N22.Sim`, `N22.UniversalAt` (all finite outcome types, arbitrary ranks).
- Monotonicity and closure: `N22.UniversalAt.mono`, `N22.depol_mem_Sim`, `N22.universalAt_zero`.
- Compactness and optimality conditions: `N22.isCompact_Sim`, `N22.helstrom_optimality`.
- Contact reduction: `N22.contact_reduction`, `N22.universalAt_of_normalized` (failure ⇒ ≤ d² linearly independent rank-one contacts in strict failure).
- Elementary tests: `N22.trace_one_ternary`, `N22.binary_cap`, `N22.zero_cost`, `N22.sampling_ternary`.
- `N22.hesseCubic_unique_root_ge_half`: (1+4cos(π/9))/6 is the root ≥ 1/2 of 72x³−36x²−18x+1.

Not formalized: the strategy constructions of the 141/200, 3/5 and 19/25 proofs, the derivation of their polynomial inequalities, and verified checkers for their certificates. The statements `UniversalAt 3 (141/200)`, `UniversalAt 4 (3/5)` and `UniversalAt 3 (19/25)` are defined but not proved in Lean.

### Verification and reproducibility (optional)

Every certificate has a stand-alone verifier (Python 3.10+, standard library only). Run each from an empty directory with assertions enabled; `R` is `research/hesse-n22/workspace/try` in a checkout of 6942ba616cf90121cd9fdc1a03f45f3bac40e99a:

```sh
cd "$(mktemp -d)"
python3 -ISB "$R/free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz"   # 141/200
python3 -ISB "$R/free-mass-cover/ququart/transfer/verify_transfer.pyz"                    # 7/10 and 3/5
python3 -ISB "$R/qutrit-three-quarters/replay.py" "$R/qutrit-beyond755/v760.gz" 19/25     # 19/25
python3 -ISB "$R/qutrit-beyond755/affine_check.py" "$R/qutrit-beyond755/affine760.gz" 19/25
```

Expected final lines: `Unrestricted qutrit projective simulability certified at 141/200`; `Unrestricted ququart projective simulability certified at 3/5.`; `visibility 19/25 net 14837787123729201/19703248369745920` then `PASS`; `visibility 19/25 net 1137500628808064973/1379227385882214400` then `PASS`. Measured on GitHub Actions: 53 s, 60 s, 23 s and 25 s, each under 110 MB.

The paper's Section "Certificates and reproducibility" lists all commands and SHA-256 digests. Continuous integration (https://github.com/sparklesviii23/solved-conjectures/actions/runs/48985958456) checks the frozen input digests, replays every verifier from empty directories, builds the Lean project, runs the axiom audit and builds the PDF. Deliberately corrupted certificates are rejected; the logs are in `n22-package/replay/`.

### AI-use statement

The research used AI systems under my direction: ChatGPT and Codex (as stated in #89) and other AI agents, including Claude, for exploration, numerical search, certificate generation, verifier code and working notes. The self-contained paper, the proof reconstruction and audit, the replays and corruption tests, the Lean formalization and the CI were produced with Claude Code (Claude Opus 5.5) under my direction.

### Confirmation

- [ ] The linked source is public, and it has not been withdrawn by its authors.
- [ ] I agree that my contribution is published under the repository's licenses (CC BY 4.0 for content, MIT for code), and I have the right to submit it.

*(Left unticked on purpose: only the repository owner can make these confirmations.)*
