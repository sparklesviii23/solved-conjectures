# 311 · Baran, Hermon, Šarković and Sousi, Conjecture 7.1 - Cutoff for random walks with a weighted random matching

**Status: Proved**

Add a uniform perfect matching of weight $\varepsilon$ to a connected graph of bounded degree on $n$ vertices. Let $h_x$ be the entropy of the first matching step from $x$, and let $h$ be its average over starting vertices.

If $\max_x h_x=o(\log n)$, the random walk has total variation cutoff with high probability. Its mixing time has order $\log n/(\varepsilon h)$. This also answers Open Problem 7.2 and gives Conjecture 7.3 in the same paper.

When $\varepsilon\to0$, the proof gives a more precise location. For each fixed $0<\delta<1$ and mean base degree $\bar d$,

$$
\frac{t_{\rm mix}(\delta)}{(\bar d+\varepsilon)\log n/(\varepsilon h)}
\ \xrightarrow{\ \mathbb P\ }\ 1.
$$

## Proof

Observe the walk each time it crosses a matching edge. From a uniform start, a comparison with a tree of copies of the original graph controls the probability that two walks meet.

A separate argument treats the worst starting vertex. It reveals a small part of the matching and stops parts of the distribution as they spread out. A concentration estimate for the remaining pairs applies to all starting vertices on the same graph.

The proof uses Theorem 5(a) and the absolute relaxation time estimate in Lemma 4.5 of the source paper.

## Source and checks

- [Problem statement and assumptions](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)
- Zsuzsanna Baran, Jonathan Hermon, Anđela Šarković and Perla Sousi, [Phase transition for random walks on graphs with added weighted random matching](https://doi.org/10.1007/s00440-024-01342-9), Section 7.1

Run `sh verify.sh` here with Python 3.10 or later. The program checks the transition and duration equations, changes of matching partners, the initial exploration and finite tree bounds. The limit statements depend on the written proof. Independent review is welcome.

## Credit and reuse

If you build on this work, please credit Vlad-Andrei Pomirleanu and cite the result or the specific file you used. If you are unsure how to cite it or need different terms, [please get in touch][reuse-contact].

© 2026 **Vlad-Andrei Pomirleanu** · [MIT for code and formal proofs](../../../LICENSE) · [CC BY 4.0 for original text and figures][cc-by]

[reuse-contact]: https://github.com/sparklesviii23/solved-conjectures/issues/new
[cc-by]: https://creativecommons.org/licenses/by/4.0/

[↑ Solved Conjectures · The whole ledger](../../../README.md#ledger)
