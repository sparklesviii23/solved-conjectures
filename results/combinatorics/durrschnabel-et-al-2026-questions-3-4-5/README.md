# 255 · Dürrschnabel et al., Questions 3–5 - Unbounded relative dimension of planar posets

**Status: Proved**

A finite poset with an upward planar diagram can have arbitrarily large relative dimension. In these examples, each block has local dimension at most 9. The Boolean dimension of the entire poset is at most 36.

| Question in *Relative Dimension of Posets* | Answer |
| --- | --- |
| 3. Does planarity of the diagram bound relative dimension? | No |
| 4. Does a common bound for the blocks give a bound for the poset? | No |
| 5. Can bounded Boolean dimension occur with unbounded relative dimension? | Yes |

For each integer $h\ge 2$, the proof gives a poset with relative dimension at least $h^2/(2h+7)$. The diagram consists of a tree of planar pieces. Selected vertices become chains. The chain lengths control the average cost of reversing incomparable pairs.

- [Questions and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The tests check segment intersections, the count at height two, and Boolean comparisons in three finite diagrams. The last comparison test uses a fixed sample.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
