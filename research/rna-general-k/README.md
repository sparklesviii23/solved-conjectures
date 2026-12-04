# RNA designability with any number of short helices

**Copyright and reuse:** © 2026 Vlad-Andrei Pomirleanu. All rights reserved. See the [rights notice](LICENSE); third-party materials remain subject to their own terms. Please credit the author and cite the [Zenodo record](https://doi.org/10.5281/zenodo.24833364).

This research package presents a proposed general theorem, its written proof, a Lean formalization, and sequence-design programs. Independent human expert review of the definitions and proof is pending.

## Statement

For every finite noncrossing RNA secondary structure avoiding the forbidden motifs `m5` and `m3•` and having no maximal helix of length one, there is a sequence over A, C, G, U for which the target is the unique compatible noncrossing structure with the maximum number of pairs. Pairing is Watson–Crick only (A–U and C–G); adjacent positions may pair. There is no bound on the number of maximal helices of length two. See [the proof](proof.md) for definitions and argument.

## Evidence and scope

- [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex): Pomirleanu Vlad-Andrei, *Every Motif-Free RNA Secondary Structure Without Isolated Base Pairs Is Designable in the Watson–Crick Maximum-Pair Model*. The complete write-up: model, construction, address lemma, ranked-separation uniqueness criterion, worked examples, Lean correspondence and computations. It also derives the characterization that a target without isolated base pairs is designable if and only if it avoids `m5` and `m3•`.
- [Independent re-check](supplement/): a separate implementation of the construction with its own exact optimum counter in C. It checks all 228,162 admissible targets of length at most 22 and 2,000 random targets up to 400 nt with up to 44 length-two helices. Replay with `cd research/rna-general-k/supplement && python3 check_construction.py 22 2000 20261204` (about 9 s; needs a C compiler).
- [Written proof](proof.md): construction, address lemma, and the argument against all competing folds.
- [Lean modules](lean/): `ContourProof.all_targets` states the general theorem using the upstream RNA definitions. `ContourProof.every_budget` is the explicit bounded-k consequence. The kernel replay checks six modules, including the bridge to the upstream model. The printed dependencies are Lean's standard `propext`, `Classical.choice`, and `Quot.sound`.
- [Formal audit](review/formal-audit.md), [address audit](review/address_audit.md), and [tie bridge audit](review/tie_bridge_audit.md): written reviews and scope of supporting results. These are research notes and may describe intermediate stages.
- [Exact construction check](evidence/monotone-exact.txt): 21,949 admissible targets of length at most 18, plus larger examples and mutation controls. Replay with `python3 research/rna-general-k/design/verify_monotone.py` from the repository root. This finite check corroborates examples; the general theorem is established separately in Lean.
- [Design code](design/): `monotone_design.py` implements the written construction; `rnadesign.py` offers an independent separated-coloring search and maximum-fold counters. The latter is not the Lean theorem's extracted program and its search may stop at configured limits.

This is a combinatorial pair-count model, not a thermodynamic or experimental folding guarantee. The theorem and the correspondence of its formal definitions to the intended biological and mathematical conventions have not been independently reviewed by a human subject-matter expert.

## Replay Lean

The replay uses the Lean project from [Jogalekar's upstream repository](https://github.com/ajogalekar/rna-at-most-two-short-helices), commit `bf7541f36d03d935f44745d4fc0a2ffc5f5e20be`, and its pinned Lean and Mathlib dependencies. Install `elan`, Git, and a working Lean build environment, then:

```sh
git clone https://github.com/ajogalekar/rna-at-most-two-short-helices.git rna-upstream
git -C rna-upstream checkout bf7541f36d03d935f44745d4fc0a2ffc5f5e20be
cd rna-upstream
lake exe cache get
lake build
cd ..
RNA_LEAN_PROJECT="$PWD/rna-upstream" bash research/rna-general-k/lean/replay_lean.sh
```

Run the commands from the root of this repository, with the upstream clone created there. The upstream project and Mathlib use their own licenses and provenance; this repository does not redistribute their source.

## Try the design tool

```sh
python3 research/rna-general-k/design/monotone_design.py '((.))((.))((.))((.))'
python3 research/rna-general-k/design/rnadesign.py check ACAGUUCAGACCAGGGGACC '((.))((.))((.))((.))'
```

The second command checks a known design by exact optimum counting. See [design instructions](design/README.md) for limits and examples.
