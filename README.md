<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg"><img src="assets/banner-light.svg" alt="Solved Conjectures: open problems from the life sciences, settled with written proof, exact computation and Lean." width="100%"></picture></p>

Each result links to its written proof, manuscript, or counterexample. Code, data and replay instructions accompany the results where available. The ledger distinguishes written proofs, computation used in the argument, and checks by the Lean kernel.

**28 numbered evidence entries** · **12 frontier entries**

Entries state the exact scope and evidence for each result. The newer written proofs and counterexamples have not been externally refereed; no priority is claimed.

<a id="additional-checked-results"></a>

## Evidence ledger

| # | Problem and source | Result | Written | Computed | Lean 4 axioms | Artifacts |
|---:|---|---|:---:|:---:|---|---|
| 1 | [Line-graph dumbbell conjecture](results/graph-theory/line-dumbbell/README.md) · Selected topics on Wiener index | Disproved | ○ | ○ | `propext`, `Classical.choice`, `Quot.sound` (finite certificate for all dumbbell parameters at order three) | [PDF](results/graph-theory/line-dumbbell/paper.pdf) · [Lean](results/graph-theory/line-dumbbell/Proof.lean) · [Python](results/graph-theory/line-dumbbell/verify.py) · [Audit](results/graph-theory/line-dumbbell/verification.txt) |
| 2 | [Forced paths in minimum Wiener orientations](results/graph-theory/forced-path/README.md) · [Gao 2017](https://doi.org/10.1016/j.dam.2017.07.007) | Proved | ○ | ○ | `propext`, `Classical.choice`, `Quot.sound` (full existential statement) | [PDF](results/graph-theory/forced-path/paper.pdf) · [Lean](results/graph-theory/forced-path/Proof.lean) · [Python](results/graph-theory/forced-path/verify.py) · [Audit](results/graph-theory/forced-path/verification.txt) |
| 3 | [Fischer's parsimony conjecture at k = 3](results/phylogenetics/fischer-k3/README.md) · [Fischer 2024](https://doi.org/10.1007/s00026-024-00725-y) | Proved | ● | ● | `propext`, `Quot.sound` (supporting lemmas) | [PDF](results/phylogenetics/fischer-k3/paper.pdf) · [Lean](results/phylogenetics/fischer-k3/Proof.lean) · [Python](results/phylogenetics/fischer-k3/verify.py) · [Audit](results/phylogenetics/fischer-k3/verification.txt) |
| 4 | [The coloring gap for minimum Wiener orientations](results/graph-theory/coloring-gap/README.md) · [Gao 2017](https://doi.org/10.1016/j.dam.2017.07.007) | Proved | ○ | ○ | `propext`, `Classical.choice`, `Quot.sound` (full existential statement) | [PDF](results/graph-theory/coloring-gap/paper.pdf) · [Lean](results/graph-theory/coloring-gap/Proof.lean) · [Python](results/graph-theory/coloring-gap/verify.py) · [Audit](results/graph-theory/coloring-gap/verification.txt) |
| 5 | [Chordal Maximum](results/graph-theory/chordal-maximum/README.md) · [Source](https://arxiv.org/abs/2303.11405) | Disproved | ● | ● | Graph hypotheses and final score separation (supporting lemmas) | [PDF](results/graph-theory/chordal-maximum/paper.pdf) · [Lean](results/graph-theory/chordal-maximum/CounterexampleGraph.lean) · [Python](results/graph-theory/chordal-maximum/core_optimum.py) · [Audit](results/graph-theory/chordal-maximum/verification.txt) |
| 6 | [Parsimony States](results/phylogenetics/parsimony-states/README.md) · [Source](https://arxiv.org/abs/2506.09888) | Proved | ● | ○ | `propext`, `Classical.choice`, `Quot.sound` (see theorem audit) | [PDF](results/phylogenetics/parsimony-states/paper.pdf) · [Lean](results/phylogenetics/parsimony-states/Audit.lean) · [Python](results/phylogenetics/parsimony-states/paired_paths.py) · [Audit](results/phylogenetics/parsimony-states/verification.txt) |
| 7 | [Francis–Semple Conjecture 1.4](results/phylogenetics/francis-semple/README.md) · [Francis–Semple 2026](https://doi.org/10.1007/s00285-026-02483-2) | Proved (written) | ● | ○ | Not formalized | [Proof](results/phylogenetics/francis-semple/PASS05-LEGAL-REATTACHMENT.md) · [Audit](results/phylogenetics/francis-semple/PASS07-INDEPENDENT-PATH-AUDIT.md) · [C++ replay](results/phylogenetics/francis-semple/fs_final_implication_audit.cpp) |
| 8 | [Degni–Drisko Conjecture 3.12](results/combinatorics/degni-drisko/README.md) · [Degni–Drisko 2007](https://doi.org/10.37236/926) | Proved for all lengths (written) | ● | ○ | Supporting lemmas only; no end-to-end Lean proof | [PDF](results/combinatorics/degni-drisko/manuscript/degni-drisko.pdf) · [Lean](results/combinatorics/degni-drisko/lean/standalone/) · [Audit](results/combinatorics/degni-drisko/audit/PASS08-INDEPENDENT-ASSEMBLY.md) |
| 9 | [Stochastic Bulgarian solitaire, Conjecture 1 (exponential regime)](results/combinatorics/bulgarian-solitaire/README.md#conjecture-1-exponential-regime) · [Eriksson–Jonsson–Sjöstrand 2018](https://math.colgate.edu/~integers/s58/s58.pdf) | Disproved under the paper’s uniform convergence criterion | ● | ○ | Not formalized | [Counterexample](results/combinatorics/bulgarian-solitaire/README.md#conjecture-1-exponential-regime) |
| 10 | [Stochastic Bulgarian solitaire, Conjecture 2 (sparse regime)](results/combinatorics/bulgarian-solitaire/README.md#conjecture-2-sparse-regime) · [Eriksson–Jonsson–Sjöstrand 2018](https://math.colgate.edu/~integers/s58/s58.pdf) | Disproved under the paper’s uniform convergence criterion | ● | ○ | Not formalized | [Counterexample](results/combinatorics/bulgarian-solitaire/README.md#conjecture-2-sparse-regime) |
| 11 | [Stochastic Bulgarian solitaire, Conjecture 3 (critical regime)](results/combinatorics/bulgarian-solitaire/README.md#conjecture-3-critical-regime) · [Eriksson–Jonsson–Sjöstrand 2018](https://math.colgate.edu/~integers/s58/s58.pdf) | Disproved under the paper’s uniform convergence criterion | ● | ○ | Not formalized | [Counterexample](results/combinatorics/bulgarian-solitaire/README.md#conjecture-3-critical-regime) |
| 12 | [Axion mass identifiability](results/mathematical-physics/axion-identifiability/README.md) | Disproved for affine plasma with unknown field; recovery proved under separate assumptions | ● | ○ | Not formalized | [Counterexample](results/mathematical-physics/axion-identifiability/PROOF.md#structural-counterexample-affine-profiles) · [Three-setting theorem](results/mathematical-physics/axion-identifiability/PASS74-THREE-ADAPTIVE-WIDTHS.md) · [Python](results/mathematical-physics/axion-identifiability/verify_pass74.py) |
| 13 | [Colored Yang–Baxter construction](results/mathematical-physics/yang-baxter-2021/README.md) · Iantovics–Nichita 2021, §2 | Scoped derivation and classification; prior six-vertex work credited | ● | ○ | Not formalized | [PDF](results/mathematical-physics/yang-baxter-2021/paper.pdf) · [Python](results/mathematical-physics/yang-baxter-2021/construction.py) · [Audit](results/mathematical-physics/yang-baxter-2021/verification.txt) |
| 14 | [Power-of-two cycles in 3-connected cubic expanders](results/graph-theory/erdos-64-cubic-expanders/README.md) · [Erdős Problem 64](https://www.erdosproblems.com/64) | Fixed positive expansion case (written proof draft); full conjecture open | ● | ○ | 11 supporting arithmetic lemmas; graph theorems not formalized | [PDF](results/graph-theory/erdos-64-cubic-expanders/paper.pdf) · [Lean](results/graph-theory/erdos-64-cubic-expanders/Lean/) · [Replay](results/graph-theory/erdos-64-cubic-expanders/Replay/) |
| 15 | [Dark-matter mass recovery by differential spectroscopy](results/mathematical-physics/physics-01-dark-matter-streams/README.md) · Physics list #1 | Proved and disproved for separate ideal models | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-01-dark-matter-streams/README.md) |
| 16 | [Two-layer neutrino inverse problem](results/mathematical-physics/physics-02-two-layer-neutrinos/README.md) · Physics list #2 | Proved up to layer reversal in the stated models | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-02-two-layer-neutrinos/README.md) |
| 17 | [Lattice scattering with one switched reference](results/mathematical-physics/physics-04-lattice-scattering/README.md) · Physics list #4 | Proved in the compact on-site model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-04-lattice-scattering/README.md) |
| 18 | [Darboux-isospectral ringdown](results/mathematical-physics/physics-05-darboux-ringdown/README.md) · Physics list #5 | Proved for the stated residue model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-05-darboux-ringdown/README.md) |
| 19 | [Resetting diffusion from joint exit data](results/mathematical-physics/physics-06-resetting-diffusion/README.md) · Physics list #6 | Proved in the ideal diffusion model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-06-resetting-diffusion/README.md) |
| 20 | [Three-state hidden dissipation](results/mathematical-physics/physics-07-hidden-dissipation/README.md) · Physics list #7 | Proved in the positive three-state model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-07-hidden-dissipation/README.md) |
| 21 | [Two-layer run-and-tumble exit inverse problem](results/mathematical-physics/physics-08-run-and-tumble/README.md) · Physics list #8 | Disproved for arbitrary fixed starts; proved under bracketing | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-08-run-and-tumble/README.md) |
| 22 | [Mass versus spring faults in an SSH chain](results/mathematical-physics/physics-09-spring-chain-faults/README.md) · Physics list #9 | Proved in the calibrated single-fault model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-09-spring-chain-faults/README.md) |
| 23 | [V-qutrit Lindblad feasibility](results/mathematical-physics/physics-10-v-qutrit-feasibility/README.md) · Physics list #10 | Proved at leading order in the stated model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-10-v-qutrit-feasibility/README.md) |
| 24 | [Rank-three binary processes on a qubit](results/mathematical-physics/physics-11-qubit-ellipse/README.md) · Physics list #11 | Proved for the stated realization problem | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-11-qubit-ellipse/README.md) |
| 25 | [Finite-clock off-grid work obstruction](results/mathematical-physics/physics-12-finite-clock-work/README.md) · Physics list #12 | Disproved for the bare-clock principal-log readout | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-12-finite-clock-work/README.md) |
| 26 | [Two-detector bosonic nonclassicality](results/mathematical-physics/physics-13-two-detector-nonclassicality/README.md) · Physics list #13 | Proved in the stated detector model | ● | ○ | Not formalized | [Proofs and replay](results/mathematical-physics/physics-13-two-detector-nonclassicality/README.md) |
| 27 | [Optimal fixed-window axion profile calibration](results/mathematical-physics/axion-fixed-window-calibration/README.md) · Axion queue #2 follow-up | Proved in the calibrated ideal model; optimal certification rate | ● | ○ | Not formalized | [Proof](results/mathematical-physics/axion-fixed-window-calibration/PROOF.md) · [Python](results/mathematical-physics/axion-fixed-window-calibration/verify.py) · [Audit](results/mathematical-physics/axion-fixed-window-calibration/verification.txt) |
| 28 | [Palindrome multiplication by 11](results/number-theory/oeis-a071272/README.md) · [OEIS A071272](https://oeis.org/A071272) | Middle-pair conjecture disproved; complete adjacent-digit criterion proved | ● | ● (replay) | Lean source, not kernel-checked | [PDF](results/number-theory/oeis-a071272/paper.pdf) · [Lean](results/number-theory/oeis-a071272/lean/A071272.lean) · [Python](results/number-theory/oeis-a071272/verify.py) · [Replay result](results/number-theory/oeis-a071272/python-verification.txt) |

Written: written proof is part of the argument · Computed: exact computation is part of the argument · ● yes · ○ no

## Featured papers

- [A sharp state bound for maximum parsimony distance](results/phylogenetics/parsimony-states/paper.pdf) · [Proof and replay files](results/phylogenetics/parsimony-states/). A convex optimal character uses at most k+1 states.
- [A chordal graph whose maximum Wiener orientation cannot be strongly connected](results/graph-theory/chordal-maximum/paper.pdf) · [Proof and replay files](results/graph-theory/chordal-maximum/). An 8,132-vertex counterexample, with a written argument, exact enumeration and supporting Lean lemmas.


<table><tr>
<td width="46%" valign="top"><a href="results/graph-theory/line-dumbbell/paper.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/line-dumbbell-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/cards/line-dumbbell-light.png"><img src="assets/cards/line-dumbbell-light.png" alt="First page of A small-order counterexample to the line-graph dumbbell conjecture" width="100%"></picture></a></td>
<td valign="top"><sub>GRAPH THEORY · COUNTEREXAMPLE</sub><br><h3>Line-graph dumbbell conjecture</h3>At order three, every dumbbell under the two-clique construction has line-graph Wiener index 1. The triangle has score 3. This addresses the all-orders statement.<br><br><b>Status</b> Disproved · Not yet independently refereed<br><b>Evidence</b> Written proof + Lean kernel replay + independent finite checks<br><b>Question from</b> Martin Knor, Riste Škrekovski, Aleksandra Tepeh, Conjecture 7.9 (2016); restated as Conjecture 69 (2024)<br><br><a href="results/graph-theory/line-dumbbell/paper.pdf">PDF</a> · <a href="results/graph-theory/line-dumbbell/Proof.lean">Lean</a> · <a href="results/graph-theory/line-dumbbell/verify.py">Python</a> · <a href="results/graph-theory/line-dumbbell/verification.txt">Audit</a> · <a href="results/graph-theory/line-dumbbell/README.md">Entry</a></td>
</tr></table>

<table><tr>
<td width="46%" valign="top"><a href="results/graph-theory/forced-path/paper.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/forced-path-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/cards/forced-path-light.png"><img src="assets/cards/forced-path-light.png" alt="First page of Forcing long paths in minimum Wiener index orientations" width="100%"></picture></a></td>
<td valign="top"><sub>GRAPH THEORY · FULL PROOF</sub><br><h3>Forced paths in minimum Wiener orientations</h3>For every k ≥ 3, a finite 3-colorable graph forces a directed path of length k in every minimum Wiener index orientation.<br><br><b>Status</b> Proved · Not yet independently refereed<br><b>Evidence</b> Written proof + Lean kernel replay + independent finite checks<br><b>Question from</b> Yibin Fang, Yubin Gao, Conjecture 19 in the 2024 survey<br><br><a href="results/graph-theory/forced-path/paper.pdf">PDF</a> · <a href="results/graph-theory/forced-path/Proof.lean">Lean</a> · <a href="results/graph-theory/forced-path/verify.py">Python</a> · <a href="results/graph-theory/forced-path/verification.txt">Audit</a> · <a href="results/graph-theory/forced-path/README.md">Entry</a></td>
</tr></table>

<table><tr>
<td width="46%" valign="top"><a href="results/phylogenetics/fischer-k3/paper.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/fischer-k3-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/cards/fischer-k3-light.png"><img src="assets/cards/fischer-k3-light.png" alt="First page of Maximum parsimony recovers every binary tree from its score-three characters at the sharp bound n ≥ 12" width="100%"></picture></a></td>
<td valign="top"><sub>PHYLOGENETICS · SHARP CASE OF A CONJECTURE</sub><br><h3>Fischer&#x27;s parsimony conjecture at k = 3</h3>For every n ≥ 12, a binary tree is the unique maximum-parsimony tree for the alignment of all its score-three characters. This is the k = 3 case of Fischer&#x27;s Conjecture 2, at exactly the predicted bound.<br><br><b>Status</b> Proved · Not yet independently refereed<br><b>Evidence</b> Hybrid: written proof + exact computation + Lean lemmas<br><b>Question from</b> Mareike Fischer, Conjecture 2<br><br><a href="results/phylogenetics/fischer-k3/paper.pdf">PDF</a> · <a href="results/phylogenetics/fischer-k3/Proof.lean">Lean</a> · <a href="results/phylogenetics/fischer-k3/verify.py">Python</a> · <a href="results/phylogenetics/fischer-k3/verification.txt">Audit</a> · <a href="results/phylogenetics/fischer-k3/README.md">Entry</a></td>
</tr></table>

<table><tr>
<td width="46%" valign="top"><a href="results/graph-theory/coloring-gap/paper.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/coloring-gap-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/cards/coloring-gap-light.png"><img src="assets/cards/coloring-gap-light.png" alt="First page of A strict gap between minimum Wiener orientations and coloring-induced orientations" width="100%"></picture></a></td>
<td valign="top"><sub>GRAPH THEORY · FULL PROOF</sub><br><h3>The coloring gap for minimum Wiener orientations</h3>For every k ≥ 3, a finite 3-colorable graph has smaller minimum Wiener index than every orientation induced by a proper k-coloring.<br><br><b>Status</b> Proved · Not yet independently refereed<br><b>Evidence</b> Written proof + Lean kernel replay + independent finite checks<br><b>Question from</b> Yibin Fang, Yubin Gao, Conjecture 20 in the 2024 survey<br><br><a href="results/graph-theory/coloring-gap/paper.pdf">PDF</a> · <a href="results/graph-theory/coloring-gap/Proof.lean">Lean</a> · <a href="results/graph-theory/coloring-gap/verify.py">Python</a> · <a href="results/graph-theory/coloring-gap/verification.txt">Audit</a> · <a href="results/graph-theory/coloring-gap/README.md">Entry</a></td>
</tr></table>

## Figures

<a href="results/phylogenetics/fischer-k3/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/figures/fischer-k3-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/figures/fischer-k3-light.svg"><img src="assets/figures/fischer-k3-light.svg" alt="Every unlabelled reference shape on 12–21 leaves is certified. Each bar shows how the shapes at that size split across certificate tiers. The number on the right is the shape count." width="100%"></picture></a>

<sub>Every unlabelled reference shape on 12–21 leaves is certified. Each bar shows how the shapes at that size split across certificate tiers. The number on the right is the shape count.</sub>

## Frontier

Problems under active attack. Status changes only when a full entry lands in `results/`.

| Problem | Field | Source | Status | Notes |
|---|---|---|---|---|
| Fischer's Conjecture 2 for k ≥ 4 | Phylogenetics | [Fischer, Ann. Comb. 2024](https://doi.org/10.1007/s00026-024-00725-y) | Open | Known for k ≤ 3 at n ≥ 3k + 3. The pendant-flip counting gives every k ≥ 2 at n ≥ max(48(k−1)², 2^k (k−1)). |
| RNA designability with three helices of length two | RNA structure | [Jogalekar, arXiv 2608.25194](https://arxiv.org/abs/2608.25194) | In progress | Watson–Crick model, no isolated pairs. Up to two short helices is known. The three-helix case is under investigation. |
| Chemical Regularity | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Signed Double Star | Graph theory | [Problem source](https://arxiv.org/abs/2106.11869) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Orchard Containment | Phylogenetics | [Problem source](https://pure.tudelft.nl/ws/portalfiles/portal/101018093/final_version_2610.pdf) | In progress | Lean certificate under the arc-multiset convention. Source correspondence for the contraction convention remains open. |
| Maximum Diameter | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Minimum Diameter | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Even Budget | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Odd Budget | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Acyclic Minimum | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Odd Cycle | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |
| Line Barbell | Graph theory | [Problem source](https://arxiv.org/pdf/2303.11405) | In progress | Research in progress. No general proof or disproof verified for the source statement. |

## How a result is certified

Each entry passes these checks before it is listed. The ledger shows which ones a given proof relies on.

1. **Statement.** The theorem is stated with every quantifier and convention, and compared with the cited source.
2. **Written proof.** The paper gives the argument. Steps that depend on computation are marked as such.
3. **Exact computation.** Certificates use integer arithmetic only. Critical counts are checked by a second, independent program.
4. **Lean kernel.** Formalized parts compile with warnings as errors. `#print axioms` shows only `propext`, `Classical.choice` or `Quot.sound`.
5. **Replay.** `verify.sh` reruns everything from the archived sources. `verification.txt` records the output and the SHA-256 of every checked file.

## Reproduce

```sh
bash scripts/verify_all.sh
```

This runs every entry's `verify.sh`. It needs Python 3, a C++17 compiler and Lean via elan. To rebuild this page, the cards and the figures, run `python3 scripts/build_site.py` with Pillow and Poppler installed.

[Contributing](CONTRIBUTING.md) · Maintained by [sparklesviii23](https://github.com/sparklesviii23)
