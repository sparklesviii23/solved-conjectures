# 205 · Georgiou et al., Section 5 - Bounded support for optimal oblivious self-distance rendezvous on the integer line

**Status: Proved**

For every known initial distance $2d$ with $d$ a positive integer, an optimal strategy exists. Every optimal strategy keeps each walk within a finite distance of its start.

A walk with unbounded range and finite mean meeting time admits a change that reduces that mean. At selected even distances, each agent moves toward its own start slightly more often. A comparison of expected visits shows why the time saved on the far side exceeds the extra time on the near side.

The proof gives no explicit bound on the range. It does not certify the particular strategies proposed for $d=2$ through $6$.

## Files

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` in this folder. The checks use 18 finite examples. The proof covers walks of unbounded range.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
