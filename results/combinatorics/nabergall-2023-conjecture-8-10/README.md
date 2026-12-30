# 133 · Nabergall, Conjecture 8.10 - Bipartite chord diagrams with one terminal chord and Baxter numbers

**Status: Proved**

For $m\ge2$, the number of chord diagrams of size $m$ with a bipartite intersection graph and exactly one terminal chord is the Baxter number of index $m-1$.

Two-coloring the chords gives a rooted planar map with a spanning tree. Deletion and contraction of the root edge count the trees with one terminal chord. The result is twice a count of bipolar orientations. Each diagram has exactly two colorings, so these factors cancel.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Enumeration checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use a two-color stack recurrence and an independent enumeration of small uncolored diagrams.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
