# 292 · Lüderssen, Nießen and Rathke, Problem 5.4 - Threshold bias of the a-Budget Hamilton Game

**Status: Proved**

For each fixed savings rate $a>0$, the threshold bias is exactly $\lceil 1/a\rceil$ for all sufficiently large $n$. If $a$ tends to zero as $n$ increases, then

$$q_H(n,a)=(1+o(1))\frac{n}{an+\log n}.$$

Here $\log$ is the natural logarithm. The formula includes the ordinary game at $a=0$. The two terms in the denominator have the same size when $a=(\log n)/n$.

The [written proof](paper.pdf) gives uniform bounds for varying $a$. It also gives an exact recursion for every finite $n$ and $a$. The recursion has exponential cost. The asymptotic bounds alone do not decide each integer transition.

Breaker can save edges before an attack on vertices of low Maker degree. Maker can build paths and protect vertices that Breaker attacks. The final cycle uses all the paths that remain after a small number of cuts.

See the [problem and source](problem.md) and [LaTeX file](paper.tex).

## Checks

Run `sh verify.sh` here with Python 3.10 or later and shasum. The check compares the minimum balance with direct play on 471,435 combinations of positions and parameters on three to five vertices. It tests 13,870 path graphs with choices of chords and prescribed pairs through six vertices. These tests cover finite cases only.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
