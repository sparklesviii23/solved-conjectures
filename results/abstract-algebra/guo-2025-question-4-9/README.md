# 144 · Guo, Question 4.9 - A bound for the delooping level and the big finitistic dimension of left serial algebras

**Status: Proved**

The answer to the unboundedness question is negative. For a finite-dimensional left serial algebra $A$ over an algebraically closed field,

$$0\le \operatorname{dell}(A^{\mathrm{op}})-\operatorname{Findim}(A)\le1.$$

A nonprojective syzygy of a simple module on the serial side has two endpoints on a walk. If both endpoints are periodic under the map defined by the projective lengths, the syzygy has predecessors of all orders. Otherwise a single arrow gives a left ideal of finite projective dimension and a lower bound for the big finitistic dimension.

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Small quivers](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. It compares an upper bound and a lower bound in 18,791 labelled models. The computations need no assumptions about decomposition of arbitrary modules.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
