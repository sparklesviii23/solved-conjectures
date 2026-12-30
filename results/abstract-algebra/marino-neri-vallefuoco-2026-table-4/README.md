# 248 · Marino, Neri and Vallefuoco, Table 4 - Covering radii of one-dimensional rank-metric codes over F(q⁶)

**Status: Proved**

For every prime power $q$, the possible covering radii of the four code families are as follows.

| Length $n$ | Minimum rank distance $d$ | Possible covering radii |
|---:|---:|---:|
| 5 | 3 | 4 |
| 6 | 3 | 4 and 5 |
| 6 | 4 | 4 |
| 7 | 4 | 5 |

The code has dimension one over $\mathbb F_{q^6}$. The rank is measured over $\mathbb F_q$. The proof uses the trace pairing to express the radius in terms of bilinear forms. For length six and distance four it excludes a 2-club of rank six in the projective line.

The proof includes a finite calculation. Section 7 explains the reductions, the field arithmetic and the enumeration. Run `sh verify.sh` here with Python 3 and a C++17 compiler. The check requires no external packages.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite cases](finite.cpp), [runner](verify.py) and [record of the run](verification.txt)

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
