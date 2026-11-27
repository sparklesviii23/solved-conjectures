<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg"><img src="assets/banner-light.svg" alt="Solved Conjectures: open problems from the life sciences, settled with written proof, exact computation and Lean." width="100%"></picture></p>

Each result here comes with a paper, the code and data that back it, and a replay script. Every entry states exactly which parts are written mathematics, which are exact computation, and which are checked by the Lean kernel.

**1 result** · **1 field** · **2 open targets**

## Papers

<table><tr>
<td width="46%" valign="top"><a href="results/phylogenetics/fischer-k3/paper.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/fischer-k3-dark.png"><source media="(prefers-color-scheme: light)" srcset="assets/cards/fischer-k3-light.png"><img src="assets/cards/fischer-k3-light.png" alt="First page of Maximum parsimony recovers every binary tree from its score-three characters at the sharp bound n ≥ 12" width="100%"></picture></a></td>
<td valign="top"><sub>PHYLOGENETICS · SHARP CASE OF A CONJECTURE</sub><br><h3>Fischer&#x27;s parsimony conjecture at k = 3</h3>For every n ≥ 12, a binary tree is the unique maximum-parsimony tree for the alignment of all its score-three characters. This is the k = 3 case of Fischer&#x27;s Conjecture 2, at exactly the predicted bound.<br><br><b>Status</b> Proved · Not yet independently refereed<br><b>Evidence</b> Hybrid: written proof + exact computation + Lean lemmas<br><b>Question from</b> Mareike Fischer, Conjecture 2<br><br><a href="results/phylogenetics/fischer-k3/paper.pdf">PDF</a> · <a href="results/phylogenetics/fischer-k3/Proof.lean">Lean</a> · <a href="results/phylogenetics/fischer-k3/verify.py">Python</a> · <a href="results/phylogenetics/fischer-k3/verification.txt">Audit</a> · <a href="results/phylogenetics/fischer-k3/README.md">Entry</a></td>
</tr></table>

## Evidence ledger

| Problem and source | Result | Written | Computed | Lean 4 axioms | Artifacts |
|---|---|:---:|:---:|---|---|
| [Fischer's parsimony conjecture at k = 3](results/phylogenetics/fischer-k3/README.md) · [Fischer 2024](https://doi.org/10.1007/s00026-024-00725-y) | Proved | ● | ● | `propext`, `Quot.sound` (supporting lemmas) | [PDF](results/phylogenetics/fischer-k3/paper.pdf) · [Lean](results/phylogenetics/fischer-k3/Proof.lean) · [Python](results/phylogenetics/fischer-k3/verify.py) · [Audit](results/phylogenetics/fischer-k3/verification.txt) |

Written: written proof is part of the argument · Computed: exact computation is part of the argument · ● yes · ○ no

## Figures

<a href="results/phylogenetics/fischer-k3/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/figures/fischer-k3-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/figures/fischer-k3-light.svg"><img src="assets/figures/fischer-k3-light.svg" alt="Every unlabelled reference shape on 12–21 leaves is certified. Each bar shows how the shapes at that size split across certificate tiers. The number on the right is the shape count." width="100%"></picture></a>

<sub>Every unlabelled reference shape on 12–21 leaves is certified. Each bar shows how the shapes at that size split across certificate tiers. The number on the right is the shape count.</sub>

## Frontier

Problems under active attack. Status changes only when a full entry lands in `results/`.

| Problem | Field | Source | Status | Notes |
|---|---|---|---|---|
| Fischer's Conjecture 2 for k ≥ 4 | Phylogenetics | [Fischer, Ann. Comb. 2024](https://doi.org/10.1007/s00026-024-00725-y) | Open | Known for k ≤ 3 at n ≥ 3k + 3. The pendant-flip counting gives every k ≥ 2 at n ≥ max(48(k−1)², 2^k (k−1)). |
| RNA designability with three helices of length two | RNA structure | [Jogalekar, arXiv 2608.25194](https://arxiv.org/abs/2608.25194) | In progress | Watson–Crick model, no isolated pairs. Up to two short helices is known. The three-helix case is under investigation. |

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
