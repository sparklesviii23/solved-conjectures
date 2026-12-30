# 310 · Chin, Question 5.1 - Failure of the random graph sandwich for lower tails of star counts

**Status: Disproved**

Take the two-edge path $H=K_{1,2}$ and $p=(\log\log n)/n$. Let $G_{\mathrm L}$ have the distribution of $G(n,p)$ conditioned to contain at most a fraction $\eta$ of the expected number of copies of $H$.

For every fixed $0<\eta<1$ and $0<\varepsilon<1$, the probability of the lower inclusion tends to **zero** in every coupling. This includes the replica symmetric range in the question.

## Maximum degree

The proof applies to every fixed star $K_{1,r}$ with $r\ge2$. Put $d=np$ and $a=\eta^{1/r}$. If $d$ tends to infinity and $d=o(\log n)$, then

$$
\frac{\Delta(G_{\mathrm L})}{(d^{r-1}\log n)^{1/r}}
\ \xrightarrow{\ \mathbb P\ }\
\left(\frac{2r a^{r-1}}{\log(1/a)}\right)^{1/r}.
$$

In $G(n,cp)$, the same ratio tends to infinity in probability for every fixed $c>0$. An included graph cannot have a larger maximum degree. This rules out the proposed coupling with $c=(1-\varepsilon)a$.

The proof compares weighted graph counts after the addition or deletion of edges. For the lower bound on the conditioned maximum degree, it constructs a graph with one vertex of high degree. That vertex identifies the center when the construction is reversed.

## Source and checks

- [Problem statement](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)
- Byron Chin, [Finding thresholds and structure in discrete random models](https://dspace.mit.edu/server/api/core/bitstreams/7d81108c-f89c-43b3-a8f7-075f0b6ea89e/content), MIT, 2026, Question 5.1, p. 107

Run `sh verify.sh` here with Python 3.10 or later. The program checks finite counting identities for stars with two, three and four edges. The asymptotic bounds depend on the written proof. Independent review is welcome.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
