# 218 · Ma, Open Problem 1.2 - Second-order height of discrete-time critical beta-splitting trees

**Status: Proved**

The answer to the proposed nondegenerate limit question is **no**. In the consistent coupling, there are constants $0<c_1<c_2$ such that almost surely, for all sufficiently large $n$,

$$
c_1(\log n)^{4/3}\ \le\ C_{\rm ht}(\log n)^2-L_n^*\ \le\ c_2(\log n)^{4/3}.
$$

Thus the centered height divided by $(\log n)^{3/2}$ tends to zero. The bounds establish the order of the correction. They do not identify a limiting constant or a law after finer centering.

The proof follows fragment sizes along a path. A path near the largest possible size supplies enough splits visible to the sampled leaves. In the other direction, no path can stay near that size for most of a long time interval. This loss reduces the accumulated height.

- [Question, split law and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact checks](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The finite checks concern the splitting rates and the change of measure. The almost-sure bounds are proved in the paper.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
